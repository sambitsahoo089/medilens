# MediLens

**Live app: <https://medilens-zanm.onrender.com>**

Upload a lab report and get every marker explained in plain language: what each value means,
how it compares with its reference interval, what looks urgent, how it changed since last time,
and answers to your own questions about the report — in English, Hindi or Odia.

Built for a hackathon as a full product: accounts, PDF and photo upload, analysis engine, history,
comparison, trends, question answering and a regional-language layer.

> MediLens explains reports. It does not diagnose disease, prescribe medicine, or declare anyone
> healthy. Reference ranges vary by laboratory, age and sex. Always confirm with a qualified
> doctor.

## About

MediLens is a lab-report explainer. You upload a blood test PDF, a photo of the printout, or paste
its text, and it reads the markers, compares each one with its reference interval, and explains the
result in plain language — with the option to read everything in Hindi or Odia.

- **Live demo:** <https://medilens-zanm.onrender.com>
- **Demo account:** `demo@medilens.app` / `demo1234` (starts empty — upload any report to try it)
- **Hosting:** Render (free Web Service, Docker, Singapore region). The service sleeps after about
  15 minutes idle, so the first visit can take 30–50 seconds to wake up.
- **Database:** **Neon** serverless PostgreSQL (free tier). The app talks to it over the standard
  `DATABASE_URL` connection string; SQLite is used only when that variable is absent (local dev).
- **Works on phones:** the layout has a bottom tab bar, stacked report rows and full-width buttons,
  so a report can be read and uploaded from a phone.

## What it does

| Area | Detail |
| --- | --- |
| Accounts | Email + password sign-in, PBKDF2 password hashes, bearer sessions, per-user reports. A demo account is seeded on first run. |
| Upload | Text-based PDF, a photo or scan (JPG, PNG, WEBP, TIFF), TXT or CSV up to 10 MB, or paste the report text. Drag and drop, plus an optional sample-report picker that appears when sample files are present. |
| Images | Phone photos and scans are read with OCR (Tesseract), upscaled to 1400 px and flattened to greyscale before parsing. The extracted text stays visible under *Source text* so it can be checked. |
| Extraction | Regex + a curated alias catalogue (43 tests) reads name, value, unit and the reported range, converts units, and keeps ambiguous lines out instead of guessing. |
| Analysis | Sex-aware reference intervals, high/low/urgent classification, deviation from range, health score, category rollup, insights and pattern detection. |
| Summary | Below the marker breakdown, a short bullet-point summary of the whole report — flagged values with their ranges, coverage gaps and the safety note — written in the language chosen in the top bar. |
| CT / MRI reports | A typed radiology report (PDF, photo or pasted text) is recognised by itself. MediLens pulls out the clinical details, technique, **Findings** and **Impression**, and explains the words a report uses — hypodensity, infarct, effusion, degenerative changes, "correlate clinically" and about thirty more — in English, Hindi and Odia. The scanned picture is also kept so it can be opened in a viewer (zoom, move, rotate, brightness, contrast) and looked at with the doctor, and a short list of online radiologist second-opinion services is linked. MediLens does not read the picture and gives no diagnosis. |
| Coverage | Lists core screening markers that this report did not test, and lines it could not read. |
| Explain | Plain-language explanation and "what usually helps" for every marker, with a full test library. |
| Compare | Two reports side by side: per-marker change, better/worse direction, score delta. |
| Trends | Per-marker history chart with the reference band drawn in. |
| Ask your report | Questions answered from the report's own values, reference ranges and the test library. Every answer cites its sources. |
| Languages | Hindi and Odia names, statuses, summaries, bullet points and answers (the toggle in the top bar). |
| Safety | No diagnosis language, disclaimers throughout, urgent values called out explicitly. |

## Stack

- **Frontend:** React 18 + Vite, plain CSS, hand-built SVG charts (no chart library).
- **Backend:** Python 3.12, FastAPI, Uvicorn, Pydantic.
- **Data:** PostgreSQL on **Neon** (serverless Postgres) in production when `DATABASE_URL` is set;
  otherwise a local SQLite file — same queries, same schema.
- **PDF text:** `pypdf`, with `pdfplumber` as the fallback reader.
- **Image text:** Tesseract OCR via `pytesseract` + Pillow; the Docker image installs `tesseract-ocr`.
- **QA:** retrieval over the parsed report and catalogue (no external AI key required).
- **Layout:** one responsive layer — desktop sidebar, compact tablet shell, and a phone layout with
  a fixed app bar, bottom tab bar and stacked marker rows.
- **Deployment:** Docker image built by Render from the `Dockerfile` in this repo.

## Run it

```bash
bash run.sh
```

That creates a virtualenv, installs the Python and Node dependencies, builds the frontend and
serves everything on <http://localhost:3000> (override with `PORT=8080 bash run.sh`).
The FastAPI server serves the built React app, so there is only one process to run.

Image uploads also need the Tesseract binary (`apt install tesseract-ocr` on Debian/Ubuntu,
`brew install tesseract` on macOS). Without it, PDFs and pasted text still work and image uploads
return a clear message instead of failing.

Demo account: **demo@medilens.app / demo1234** (or press *Explore the demo workspace*). It starts
with no reports — upload a PDF, a photo or paste report text.

### PostgreSQL / Neon

```bash
export DATABASE_URL="postgresql://user:password@host:5432/medilens?sslmode=require"
bash run.sh
```

Tables are created on startup, so an empty database is enough. Without `DATABASE_URL` the app
uses the local SQLite file `backend/medilens.db`.

To use **Neon**: create a free project on <https://neon.tech>, copy the connection string from the
dashboard (it already contains `?sslmode=require`), and set it as `DATABASE_URL` — locally in your
shell, on Render under *Environment → Environment Variables*.

### Deploy

The repo ships everything Render needs:

```bash
# Render dashboard → New → Web Service → this repo, branch main, Runtime: Docker, Plan: Free
# Health check path: /api/health
# Environment variable: DATABASE_URL = <your Neon connection string>
```

`Dockerfile` installs Tesseract, builds the React bundle and starts Uvicorn on `$PORT`;
`render.yaml` describes the same service if you prefer a Blueprint; `.dockerignore` keeps the image
small. Any push to `main` triggers a redeploy.

## Project layout

```
medilens/
├── README.md                 This file
├── Dockerfile                Tesseract + multi-stage build: npm build of the frontend, then Uvicorn
├── .dockerignore             Keeps node_modules, venvs, databases and screenshots out of the image
├── render.yaml               Render Blueprint for the free Docker web service
├── run.sh                    One-command local run: venv, pip, npm, vite build, uvicorn
│
├── backend/
│   ├── requirements.txt      Python dependencies (FastAPI, Uvicorn, pypdf, pdfplumber, psycopg,
│   │                         pytesseract, Pillow)
│   ├── app/
│   │   ├── __init__.py       Package marker
│   │   ├── main.py           FastAPI app: all /api routes, PDF/image/text reading (OCR), static
│   │   │                     hosting of the built frontend, startup table creation and demo seeding
│   │   ├── auth.py           PBKDF2 password hashing, bearer session tokens, current-user dependency
│   │   ├── db.py             Persistence layer: SQLite and PostgreSQL behind one interface,
│   │   │                     schema creation, users / reports / results queries
│   │   ├── extractor.py      Report text -> test results: line parsing, alias matching,
│   │   │                     unit handling, ambiguity detection
│   │   ├── analyzer.py       Classification, deviation, health score, category rollup, insights,
│   │   │                     coverage gaps, trend series
│   │   ├── catalogue.py      The 43-test library: aliases, units, reference intervals, copy
│   │   ├── units.py          Unit conversion helpers between report units and catalogue units
│   │   ├── points.py         Bullet-point report summary, in English / Hindi / Odia
│   │   ├── radiology.py      CT/MRI report reading: Findings and Impression sections, the
│   │   │                     not-a-diagnosis notice, and the three-language explanation output
│   │   ├── radiology_viewer.py  Viewer controls and second-opinion wording, in three languages
│   │   ├── radiology_terms_neuro.py  Glossary of brain, head and spine wording a report uses
│   │   ├── radiology_terms_body.py   Glossary of chest, abdomen, pelvis and general wording
│   │   ├── qa.py             "Ask your report": retrieval over the parsed result + catalogue
│   │   ├── i18n.py           Hindi and Odia names, statuses, summaries and answers
│   │   ├── notes_hi.py       Hindi "about / high / low / tips" copy for every marker
│   │   └── notes_or.py       Odia "about / high / low / tips" copy for every marker
│   └── samples/              Optional sample reports (one CT brain report ships here, so the picker shows)
│
└── frontend/
    ├── index.html            Vite entry HTML
    ├── package.json          React, Vite and build scripts
    ├── package-lock.json     Pinned frontend dependency versions
    ├── vite.config.js        Vite config with the /api dev proxy
    └── src/
        ├── main.jsx          React root; imports the stylesheets in order
        ├── App.jsx           Router, auth guard, sidebar/bottom nav, language switch
        ├── api.js            Fetch wrapper: token storage, JSON helpers, every API call
        ├── strings.js        UI copy in English, Hindi and Odia
        ├── styles.css        Base design system: colours, layout, cards, tables
        ├── v2.css            Page-level styles for the report, compare, trends and ask views
        ├── theme.css         Visual polish layer: gradients, shadows, motion, auth screen
        ├── responsive.css    Phone and tablet layout: app bar, bottom tabs, stacked tables
        ├── scan.css          Scan viewer styles: zoom, brightness, contrast, full-size overlay
        ├── components/
        │   ├── ReportView.jsx   Shared report renderer: score, insights, markers, bullet summary;
        │   │                     hands CT/MRI reports to ImagingReport.jsx
        │   ├── ImagingReport.jsx CT/MRI report renderer: Findings, Impression, explained words,
        │   │                     questions for the doctor, the not-a-diagnosis notice and the
        │   │                     second-opinion links
        │   ├── ScanViewer.jsx   The uploaded scan picture in a viewer — zoom, move, rotate,
        │   │                     brightness and contrast, shown but never read
        │   └── ScoreRing.jsx    SVG health-score ring
        ├── assets/             3D hero and welcome illustrations
        └── pages/
            ├── Login.jsx        Sign in, register, demo workspace
            ├── Dashboard.jsx    Score summary, recent reports, category breakdown
            ├── Analyze.jsx      Upload (PDF / image / text, lab or CT/MRI report) or paste it and analyse
            ├── Reports.jsx      Report history list
            ├── ReportDetail.jsx One report in full detail
            ├── Compare.jsx      Two reports side by side
            ├── Trends.jsx       Per-marker history charts
            ├── Ask.jsx          Ask a question about a report
            └── Library.jsx      The 43-test reference library
```

Where to change what:

- New API endpoint or a new route → `backend/app/main.py`.
- New marker, alias, unit or reference range → `backend/app/catalogue.py`.
- How a value is classified, scored or summarized → `backend/app/analyzer.py`.
- Wording of the bullet-point summary → `backend/app/points.py`.
- How text is turned into results (including OCR output) → `backend/app/extractor.py`.
- Table schema or a database query → `backend/app/db.py`.
- Hindi / Odia wording → `backend/app/i18n.py`, `backend/app/notes_hi.py`, `backend/app/notes_or.py`.
- A word or phrase a CT/MRI report uses → `backend/app/radiology_terms_neuro.py` or
  `backend/app/radiology_terms_body.py`.
- Any screen → `frontend/src/pages/`, shared report UI → `frontend/src/components/`.
- Scan picture viewer → `frontend/src/components/ScanViewer.jsx`.
- Online radiologist second-opinion links → `SECOND_OPINIONS` in
  `frontend/src/components/ImagingReport.jsx`.
- Phone and tablet layout → `frontend/src/responsive.css`.

## API

All report endpoints need `Authorization: Bearer <token>`.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Service status, active database and whether image OCR is available |
| POST | `/api/auth/register` | Create an account, returns a token |
| POST | `/api/auth/login` | Sign in |
| POST | `/api/auth/demo` | Sign in to the seeded demo workspace |
| POST | `/api/auth/logout` | Revoke the current token |
| GET | `/api/auth/me` | Current user |
| POST | `/api/reports/analyze` | Upload a PDF, image (OCR), TXT or CSV and analyse it |
| POST | `/api/reports/text` | Analyse pasted text |
| GET | `/api/reports` | Your report history |
| GET | `/api/reports/{id}?lang=hi` | One report, optionally localised (includes `points`) |
| DELETE | `/api/reports/{id}` | Delete a report |
| POST | `/api/reports/{id}/ask` | Ask a question about one report |
| GET | `/api/compare?left=1&right=2` | Marker-by-marker comparison |
| GET | `/api/stats` | Dashboard numbers |
| GET | `/api/trends` | Per-marker time series |
| GET | `/api/tests?lang=or` | Test library |
| GET | `/api/samples`, `/api/samples/{id}` | Sample reports |
| POST | `/api/samples/{id}/load` | Analyse a sample into your account |

## Known limits

- Image uploads are read with OCR, so a blurry, tilted or badly lit photo can misread a number.
  The extracted text is shown under *Source text* — check it against the paper report, and prefer
  the PDF when you have one.
- CT and MRI report reading is text only. MediLens reads the radiologist's typed report; the
  scanned picture is only displayed in the viewer and never read, so MediLens cannot say what a
  scan shows, cannot "predict" what happened, and does not diagnose. Only the doctor who ordered
  the scan can interpret it — for an opinion on the pictures themselves, use a radiologist (the
  linked second-opinion services) or ask the doctor who ordered the scan.
- Reference intervals are typical adult values from the catalogue; your laboratory may print
  different ones, and the report's own range is shown when it can be read.
- Hindi/Odia cover short factual strings (names, statuses, summaries, bullet points, answers).
  Longer clinical explanations stay in English rather than being machine-translated.
- The health score is a visual summary of how many markers sit outside their intervals, not a
  medical assessment.
- The free Render service sleeps when idle, so the first request after a pause is slow.
