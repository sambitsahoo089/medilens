"""MediLens API: accounts, report analysis, Q&A, comparison and the React build."""

import io
import os
import re
import shutil
from pathlib import Path

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import auth, db, i18n, points, qa, radiology, radiology_viewer
from .analyzer import CORE_PANEL, aggregate_trends
from .analyzer import analyse as analyse_results
from .catalogue import CATALOGUE, CATEGORY_ORDER, get_test
from .extractor import (
    extract_ambiguities,
    extract_patient,
    extract_report_date,
    extract_results,
    looks_like_lab_report,
)

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIST = BASE_DIR.parent / "frontend" / "dist"
SAMPLES_DIR = BASE_DIR / "samples"
MAX_UPLOAD_BYTES = 10 * 1024 * 1024
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
# A browser-made preview of the scan itself, kept so it can be shown again.
MAX_IMAGE_CHARS = 3_000_000
IMAGE_DATA_RE = re.compile(r"^data:image/(?:png|jpe?g|webp);base64,[A-Za-z0-9+/=\s]+$")

DEMO_EMAIL = "demo@medilens.app"
DEMO_PASSWORD = "demo1234"

app = FastAPI(title="MediLens API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

db.init_db()


class SignupPayload(BaseModel):
    name: str
    email: str
    password: str


class LoginPayload(BaseModel):
    email: str
    password: str


class TextReport(BaseModel):
    text: str
    filename: str | None = None
    patient_name: str | None = None
    lang: str = "en"


class QuestionPayload(BaseModel):
    question: str
    lang: str = "en"


def _read_pdf(data: bytes) -> str:
    """Pull the text layer out of a PDF.

    Many lab PDFs print the result column with a subset font that pypdf's plain
    extract_text() silently drops, leaving only the unit and reference range.
    pdfminer reads those runs, so pdfplumber is tried first and pypdf stays as a
    fallback for files pdfplumber cannot open.
    """
    try:
        import pdfplumber
    except ImportError:  # pragma: no cover
        pdfplumber = None

    if pdfplumber is not None:
        try:
            with pdfplumber.open(io.BytesIO(data)) as pdf:
                pages = [(page.extract_text() or "") for page in pdf.pages]
            text = "\n".join(pages)
            if text.strip():
                return text
        except Exception:
            pass

    try:
        from pypdf import PdfReader
    except ImportError:  # pragma: no cover
        raise HTTPException(500, "PDF support is not installed on the server.")

    try:
        reader = PdfReader(io.BytesIO(data))
        pages = [page.extract_text() or "" for page in reader.pages]
    except Exception:
        raise HTTPException(400, "That PDF could not be opened. Try exporting it again as a text PDF.")
    return "\n".join(pages)


TESSERACT_CMD = os.environ.get("TESSERACT_CMD", "tesseract")


def _ocr_ready() -> bool:
    """True when both Pillow and the Tesseract binary are available."""
    try:
        import pytesseract  # noqa: F401
    except ImportError:
        return False
    return shutil.which(TESSERACT_CMD) is not None


# OCR often reads a zero as O/o or a one as I/l inside a number ("O.9", "l2.1").
_OCR_ZERO = re.compile(r"(?<=\d)[Oo]|[Oo](?=\.\d)")
_OCR_ONE = re.compile(r"(?<=\d)[Il]|[Il](?=\.\d)")


def _fix_common_ocr_errors(text: str) -> str:
    """Repair the handful of character swaps that change a lab value.

    Only characters wedged into a number are touched, so words like "Oxygen"
    and normal prose stay exactly as OCR read them.
    """
    text = _OCR_ZERO.sub("0", text)
    return _OCR_ONE.sub("1", text)


def _read_image(data: bytes) -> str:
    """Read a photographed or scanned report with OCR (JPG, PNG, WEBP, TIFF).

    Phone photos of lab reports are usually small and unevenly lit, so the image
    is upscaled to at least 1400 px wide and flattened to greyscale before
    Tesseract reads it. When Tesseract is missing the endpoint says so instead of
    failing with a stack trace.
    """
    try:
        from PIL import Image, ImageOps
    except ImportError:  # pragma: no cover
        raise HTTPException(503, "Image support is not installed on this server.")

    if not _ocr_ready():
        raise HTTPException(
            503,
            "Reading images is not enabled on this server. "
            "Please upload the PDF or text version of the report instead.",
        )

    try:
        image = Image.open(io.BytesIO(data))
        image.load()
    except Exception:
        raise HTTPException(
            400,
            "That image could not be opened. Try a JPG or PNG photo of the report.",
        )

    if image.mode not in ("L", "RGB"):
        image = image.convert("RGB")

    if image.width < 1400:
        scale = 1400 / max(image.width, 1)
        image = image.resize(
            (int(image.width * scale), int(image.height * scale)),
            Image.LANCZOS,
        )

    grey = ImageOps.grayscale(image)

    try:
        import pytesseract

        pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD
        text = pytesseract.image_to_string(grey, config="--oem 3 --psm 6")
    except Exception:
        raise HTTPException(
            400,
            "We could not read text from that image. Try a sharper, well-lit photo "
            "or upload the PDF version.",
        )

    if len(text.strip()) < 10:
        raise HTTPException(
            400,
            "No readable text was found in that image. Make sure the whole report is "
            "in the frame, in focus and well lit.",
        )
    return _fix_common_ocr_errors(text)


def _decode(data: bytes) -> str:
    for encoding in ("utf-8", "utf-16", "latin-1"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore")


def _with_extras(found):
    """Add the derived coverage lists that are not stored in the database."""
    present = {row["test_key"] for row in found["results"]}
    missing = []
    for key in CORE_PANEL:
        if key in present:
            continue
        test = get_test(key)
        if test:
            missing.append({"test_key": key, "name": test["name"], "category": test["category"]})
    found["missing"] = missing
    found.setdefault("ambiguous", [])
    return found


def _localise(report, lang):
    """Everything a report payload carries in the chosen language.

    The marker table, statuses and summary come from i18n; the bullet-point
    list is built on top of that localised payload so names match. A CT or MRI
    report has no marker table — its typed Findings and Impression are explained
    instead, in the same language.
    """
    raw_text = report.get("raw_text") or ""
    is_imaging = report.get("source") == "imaging" or (
        not report.get("results") and radiology.looks_like_imaging_report(raw_text)
    )
    if is_imaging:
        explained = radiology.explain(raw_text, lang)
        # The picture viewer and second-opinion wording are merged in here, so
        # radiology.py stays about reading the report text.
        explained["labels"] = {**explained["labels"], **radiology_viewer.labels(lang)}
        return {
            **report,
            "lang": i18n.normalise(lang),
            "kind": "imaging",
            "imaging": explained,
            "summary": explained["headline"],
            "points": [],
            "missing": [],
            "ambiguous": [],
            "insights": [],
        }

    payload = i18n.localise_report(report, lang)
    payload["points"] = points.summary_points(payload, lang)
    return payload


def _clean_image(image):
    """Keep a small JPEG/PNG/WebP preview the browser made, or drop it."""
    image = (image or "").strip()
    if not image or len(image) > MAX_IMAGE_CHARS:
        return None
    return image if IMAGE_DATA_RE.match(image) else None


def _process_imaging(
    text, filename, source, patient_override=None, user_id=None, lang="en", image=None
):
    """Store a typed CT/MRI report and explain its Findings and Impression.

    No marker rows are written: a scan report has no numeric results. The text
    is kept so the explanation can be rebuilt in any language later.
    """
    patient = extract_patient(text)
    if patient_override:
        patient["name"] = patient_override
    analysis = {
        "health_score": None,
        "total_tests": 0,
        "abnormal_count": 0,
        "critical_count": 0,
        "summary": radiology.headline(text, "en"),
        "insights": [],
        "results": [],
    }
    saved = db.save_report(
        filename,
        text,
        analysis,
        patient,
        extract_report_date(text),
        "imaging",
        user_id,
        image_data=_clean_image(image),
    )
    return _localise(saved, lang)


def _process_text(
    text, filename, source, patient_override=None, user_id=None, lang="en", image=None
):
    text = (text or "").strip()
    if len(text) < 10:
        raise HTTPException(400, "The report appears to be empty.")

    if radiology.looks_like_imaging_report(text):
        return _process_imaging(text, filename, source, patient_override, user_id, lang, image)

    if not looks_like_lab_report(text):
        raise HTTPException(
            400,
            "We could not recognise lab results in this document. "
            "MediLens reads text-based lab reports that list test names with values.",
        )

    results = extract_results(text)
    if not results:
        raise HTTPException(
            400,
            "No known test values were found. Supported tests include CBC, lipids, "
            "liver and kidney panels, thyroid, vitamins and inflammation markers.",
        )

    patient = extract_patient(text)
    if patient_override:
        patient["name"] = patient_override
    report_date = extract_report_date(text)
    analysis = analyse_results(text, results, patient, extract_ambiguities(text))
    saved = db.save_report(filename, text, analysis, patient, report_date, source, user_id)
    return _localise(
        {**saved, "missing": analysis["missing"], "ambiguous": analysis["ambiguous"]},
        lang,
    )


# --------------------------------------------------------------------------- #
# Accounts
# --------------------------------------------------------------------------- #

@app.post("/api/auth/register")
def register(payload: SignupPayload):
    user, token = auth.register(payload.name, payload.email, payload.password)
    return {"user": auth.public_user(user), "token": token}


@app.post("/api/auth/login")
def login(payload: LoginPayload):
    user, token = auth.login(payload.email, payload.password)
    return {"user": user, "token": token}


@app.post("/api/auth/demo")
def demo_login():
    user = db.get_user_by_email(DEMO_EMAIL)
    if not user:
        raise HTTPException(503, "The demo workspace is not available yet.")
    return {"user": auth.public_user(user), "token": auth.start_session(user["id"])}


@app.post("/api/auth/logout")
def logout(authorization: str | None = Header(None), user=Depends(auth.current_user)):
    if authorization and authorization.lower().startswith("bearer "):
        db.delete_session(authorization.split(" ", 1)[1].strip())
    return {"signed_out": True}


@app.get("/api/auth/me")
def me(user=Depends(auth.current_user)):
    return {"user": user, "storage": "postgresql" if db.USE_POSTGRES else "sqlite"}


# --------------------------------------------------------------------------- #
# Reports
# --------------------------------------------------------------------------- #

@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "service": "MediLens",
        "version": app.version,
        "database": "postgresql" if db.USE_POSTGRES else "sqlite",
        "image_ocr": _ocr_ready(),
    }


@app.post("/api/reports/analyze")
async def analyze_upload(
    file: UploadFile = File(...),
    patient_name: str | None = Form(None),
    lang: str = Form("en"),
    image: str | None = Form(None),
    user=Depends(auth.current_user),
):
    data = await file.read()
    if not data:
        raise HTTPException(400, "The uploaded file is empty.")
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Files up to 10 MB are supported.")

    name = (file.filename or "report").strip()
    suffix = Path(name).suffix.lower()

    if suffix == ".pdf":
        text = _read_pdf(data)
        source = "pdf"
    elif suffix in {".txt", ".csv", ".md"}:
        text = _decode(data)
        source = "text"
    elif suffix in IMAGE_SUFFIXES:
        text = _read_image(data)
        source = "image"
    else:
        raise HTTPException(
            400,
            "Upload a PDF, an image (JPG, PNG, WEBP, TIFF), or a TXT/CSV file.",
        )

    return _process_text(
        text, name, source, patient_name or None, user["id"], lang, _clean_image(image)
    )


@app.post("/api/reports/text")
def analyze_text(payload: TextReport, user=Depends(auth.current_user)):
    filename = payload.filename or "pasted-report.txt"
    return _process_text(payload.text, filename, "paste", payload.patient_name, user["id"], payload.lang)


@app.get("/api/reports")
def reports(user=Depends(auth.current_user)):
    return db.list_reports(user["id"])


@app.get("/api/reports/{report_id}")
def report(report_id: int, lang: str = "en", user=Depends(auth.current_user)):
    found = db.get_report(report_id, user["id"])
    if not found:
        raise HTTPException(404, "Report not found.")
    return _localise(_with_extras(found), lang)


@app.delete("/api/reports/{report_id}")
def remove_report(report_id: int, user=Depends(auth.current_user)):
    if not db.delete_report(report_id, user["id"]):
        raise HTTPException(404, "Report not found.")
    return {"deleted": True, "id": report_id}


@app.post("/api/reports/{report_id}/ask")
def ask(report_id: int, payload: QuestionPayload, user=Depends(auth.current_user)):
    found = db.get_report(report_id, user["id"])
    if not found:
        raise HTTPException(404, "Report not found.")
    return qa.answer(_with_extras(found), payload.question, payload.lang)


@app.get("/api/compare")
def compare(left: int, right: int, user=Depends(auth.current_user)):
    first = db.get_report(left, user["id"])
    second = db.get_report(right, user["id"])
    if not first or not second:
        raise HTTPException(404, "Both reports must belong to you.")
    first, second = _with_extras(first), _with_extras(second)

    def index(report):
        return {row["test_key"]: row for row in report["results"]}

    a, b = index(first), index(second)
    shared = []
    for key in sorted(set(a) & set(b)):
        row_a, row_b = a[key], b[key]
        delta = round(row_b["value"] - row_a["value"], 3)
        shared.append(
            {
                "test_key": key,
                "name": row_a["name"],
                "unit": row_a["unit"],
                "low": row_a["low"],
                "high": row_a["high"],
                "left": {k: row_a[k] for k in ("value", "status")},
                "right": {k: row_b[k] for k in ("value", "status")},
                "delta": delta,
                "direction": "up" if delta > 0 else ("down" if delta < 0 else "flat"),
                "improved": _improved(row_a, row_b),
            }
        )
    shared.sort(key=lambda row: (row["improved"] is not False, row["name"]))
    return {
        "left": _summary_of(first),
        "right": _summary_of(second),
        "shared": shared,
        "only_left": [a[k]["name"] for k in sorted(set(a) - set(b))],
        "only_right": [b[k]["name"] for k in sorted(set(b) - set(a))],
        "score_delta": (second["health_score"] or 0) - (first["health_score"] or 0),
    }


def _improved(before, after):
    """True when a marker moved towards its reference interval, None if it never left."""
    if before["status"] == "normal" and after["status"] == "normal":
        return None

    def distance(row):
        if row["status"] == "normal":
            return 0
        if row["status"] == "high":
            return row["value"] - row["high"]
        return row["low"] - row["value"]

    return distance(after) < distance(before)


def _summary_of(report):
    return {
        "id": report["id"],
        "filename": report["filename"],
        "created_at": report["created_at"],
        "health_score": report["health_score"],
        "abnormal_count": report["abnormal_count"],
        "critical_count": report["critical_count"],
        "total_tests": report["total_tests"],
    }


@app.get("/api/stats")
def stats(user=Depends(auth.current_user)):
    return db.stats(user["id"])


@app.get("/api/trends")
def trends(user=Depends(auth.current_user)):
    full = []
    for summary in db.list_reports(user["id"], 200):
        detail = db.get_report(summary["id"], user["id"])
        if detail:
            full.append(detail)
    return aggregate_trends(full)


@app.get("/api/tests")
def tests(lang: str = "en"):
    payload = []
    for test in CATALOGUE:
        payload.append({**test, "local_name": i18n.local_name(test["key"], test["name"], lang)})
    return {
        "categories": CATEGORY_ORDER,
        "tests": payload,
        "languages": [{"code": code, "label": i18n.LANG_LABELS[code]} for code in i18n.LANGS],
    }


@app.get("/api/samples")
def samples():
    if not SAMPLES_DIR.exists():
        return []
    items = []
    for path in sorted(SAMPLES_DIR.glob("*.txt")):
        items.append(
            {
                "id": path.stem,
                "title": path.stem.replace("_", " ").title(),
                "preview": path.read_text()[:180],
            }
        )
    return items


@app.get("/api/samples/{sample_id}")
def sample(sample_id: str):
    path = SAMPLES_DIR / f"{sample_id}.txt"
    if not path.exists():
        raise HTTPException(404, "Sample not found.")
    return {"id": sample_id, "text": path.read_text()}


@app.post("/api/samples/{sample_id}/load")
def load_sample(sample_id: str, lang: str = "en", user=Depends(auth.current_user)):
    path = SAMPLES_DIR / f"{sample_id}.txt"
    if not path.exists():
        raise HTTPException(404, "Sample not found.")
    return _process_text(path.read_text(), f"{sample_id}.txt", "sample", None, user["id"], lang)


@app.get("/api/education")
def education():
    return EDUCATION


EDUCATION = [
    {
        "title": "What a reference range means",
        "body": "Laboratories compare your value with a range seen in a healthy population. "
        "Being slightly outside it is common and is not the same thing as being ill.",
    },
    {
        "title": "Why one reading is not a diagnosis",
        "body": "Hydration, sleep, recent meals, exercise and even the time of day move many markers. "
        "Doctors interpret trends and symptoms, not a single number.",
    },
    {
        "title": "How MediLens scores a report",
        "body": "Each marker outside its range costs points, with a bigger penalty for values far outside it. "
        "The score is a quick visual summary, not a medical assessment.",
    },
    {
        "title": "When to act quickly",
        "body": "Very high potassium, troponin, or very low platelets are examples of values that need prompt "
        "medical review. MediLens marks these as urgent in the report view.",
    },
]


def seed_demo():
    """Create the demo account on first start. It starts with no reports."""
    if db.get_user_by_email(DEMO_EMAIL):
        return
    db.create_user("Demo Patient", DEMO_EMAIL, auth.hash_password(DEMO_PASSWORD))


seed_demo()

if FRONTEND_DIST.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")

    @app.get("/{full_path:path}")
    def serve_frontend(full_path: str):
        candidate = FRONTEND_DIST / full_path
        if full_path and candidate.is_file():
            return FileResponse(candidate)
        index = FRONTEND_DIST / "index.html"
        if index.exists():
            return FileResponse(index)
        return JSONResponse({"detail": "Frontend build not found."}, status_code=404)
