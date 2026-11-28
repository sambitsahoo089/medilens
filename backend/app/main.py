"""FastAPI application: report analysis API plus the built React frontend."""

import io
import os
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import db
from .analyzer import aggregate_trends
from .analyzer import analyse as analyse_results
from .catalogue import CATALOGUE, CATEGORY_ORDER
from .extractor import (
    extract_patient,
    extract_report_date,
    extract_results,
    looks_like_lab_report,
)

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIST = BASE_DIR.parent / "frontend" / "dist"
SAMPLES_DIR = BASE_DIR / "samples"
MAX_UPLOAD_BYTES = 10 * 1024 * 1024

app = FastAPI(title="MediLens API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

db.init_db()


class TextReport(BaseModel):
    text: str
    filename: str | None = None
    patient_name: str | None = None


def _read_pdf(data: bytes) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:  # pragma: no cover - dependency is pinned in requirements
        raise HTTPException(500, "PDF support is not installed on the server.")

    try:
        reader = PdfReader(io.BytesIO(data))
        pages = [page.extract_text() or "" for page in reader.pages]
    except Exception:
        raise HTTPException(400, "That PDF could not be opened. Try exporting it again as text PDF.")
    return "\n".join(pages)


def _decode(data: bytes) -> str:
    for encoding in ("utf-8", "utf-16", "latin-1"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore")


def _process_text(text, filename, source, patient_override=None):
    text = (text or "").strip()
    if len(text) < 10:
        raise HTTPException(400, "The report appears to be empty.")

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
    analysis = analyse_results(text, results, patient)
    saved = db.save_report(filename, text, analysis, patient, report_date, source)
    return saved


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "MediLens", "version": app.version}


@app.post("/api/reports/analyze")
async def analyze_upload(file: UploadFile = File(...), patient_name: str | None = Form(None)):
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
    elif suffix in {".png", ".jpg", ".jpeg", ".webp", ".heic"}:
        raise HTTPException(
            400,
            "Image reports need OCR, which is not enabled in this deployment. "
            "Please upload the PDF or text version of the report.",
        )
    else:
        raise HTTPException(400, "Upload a PDF, TXT or CSV file.")

    return _process_text(text, name, source, patient_name or None)


@app.post("/api/reports/text")
def analyze_text(payload: TextReport):
    filename = payload.filename or "pasted-report.txt"
    return _process_text(payload.text, filename, "paste", payload.patient_name)


@app.get("/api/reports")
def reports():
    return db.list_reports()


@app.get("/api/reports/{report_id}")
def report(report_id: int):
    found = db.get_report(report_id)
    if not found:
        raise HTTPException(404, "Report not found.")
    return found


@app.delete("/api/reports/{report_id}")
def remove_report(report_id: int):
    if not db.delete_report(report_id):
        raise HTTPException(404, "Report not found.")
    return {"deleted": True, "id": report_id}


@app.get("/api/stats")
def stats():
    return db.stats()


@app.get("/api/trends")
def trends():
    full = []
    for summary in db.list_reports(200):
        detail = db.get_report(summary["id"])
        if detail:
            full.append(detail)
    return aggregate_trends(full)


@app.get("/api/tests")
def tests():
    return {"categories": CATEGORY_ORDER, "tests": CATALOGUE}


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
def load_sample(sample_id: str):
    path = SAMPLES_DIR / f"{sample_id}.txt"
    if not path.exists():
        raise HTTPException(404, "Sample not found.")
    return _process_text(path.read_text(), f"{sample_id}.txt", "sample")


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
