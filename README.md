# MediLens

MediLens turns a laboratory report into plain language: it reads the test values,
compares each one with its reference interval, flags what is out of range and
explains what the flags generally mean. It also stores each report so markers can
be tracked over time.

Built for the college hackathon brief: **React frontend + FastAPI/uvicorn backend +
Python text analysis + SQL database**.

> MediLens is an educational tool. It does not diagnose anything and does not
> replace a doctor.

## Run it

```bash
bash run.sh
```

Then open <http://localhost:3000>. The script creates a Python virtual
environment, installs the backend requirements, builds the React app and starts
uvicorn on port 3000 (set `PORT` to change it).

### Development mode

```bash
# terminal 1 — API on :8000
cd backend && ../.venv/bin/uvicorn app.main:app --reload --port 8000

# terminal 2 — Vite dev server on :5173 (proxies /api to :8000)
cd frontend && npm run dev
```

## What it does

| Feature | Detail |
| --- | --- |
| Report upload | Text-based PDF (via `pypdf`), TXT and CSV, up to 10 MB, or paste the text directly |
| Parsing | 43-test catalogue with aliases, units and reference intervals; handles `Name 11.4 g/dL 13.5 - 17.5`, `Name: 11.4`, thousands separators and unit conversion (mmol/L → mg/dL, g/L → g/dL, µmol/L → mg/dL) |
| Interpretation | Every marker gets normal / high / low / urgent, a plain-language explanation and a practical tip |
| Urgent flags | Only genuinely dangerous thresholds (potassium ≥ 6.0, platelets ≤ 50 000, troponin ≥ 0.4, …) are labelled urgent |
| Health score | 0–100 summary: the share of out-of-range markers, with a heavier weight for urgent values |
| Trends | Every marker's history across all saved reports, with the reference band drawn on the chart |
| Storage | SQLite (`backend/medilens.db`), created automatically on first run |
| Test library | Searchable reference for all supported markers, their ranges and what high/low means |

## Layout

```
backend/
  app/
    main.py        FastAPI app + static frontend serving
    extractor.py   regex/alias based lab-value extraction
    analyzer.py    status classification, scoring, insights, trends
    catalogue.py   43 tests: aliases, units, ranges, copy
    db.py          SQLite schema and queries
  samples/         three demo reports (abnormal, follow-up, all-normal)
frontend/
  src/pages/       Dashboard, Analyze, Reports, ReportDetail, Trends, Library
  src/components/  ScoreRing, ReportView
run.sh             install + build + serve
```

## API

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/health` | Service check |
| `POST` | `/api/reports/analyze` | Upload a PDF/TXT/CSV (`file`), optional `patient_name` |
| `POST` | `/api/reports/text` | Analyze pasted text (`{"text": "...", "patient_name": "..."}`) |
| `GET` | `/api/reports` | List saved reports |
| `GET` | `/api/reports/{id}` | One report with all results and insights |
| `DELETE` | `/api/reports/{id}` | Delete a report and its results |
| `GET` | `/api/stats` | Dashboard counters and recurring flags |
| `GET` | `/api/trends` | Per-marker history across reports |
| `GET` | `/api/tests` | Full test catalogue |
| `GET` | `/api/samples`, `POST /api/samples/{id}/load` | Demo reports |

Interactive API docs are at `/docs`.

## Known limits

- Image/photo reports are rejected: OCR is not enabled in this deployment.
- Reference intervals are typical adult values; sex-specific intervals apply to
  haemoglobin, haematocrit, RBC, creatinine and uric acid when the report states
  the patient's sex.
- There is no login: reports live in this deployment's local database.
