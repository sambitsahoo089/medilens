# MediLens

**Live app: <https://medilens-zanm.onrender.com>**

Upload a lab report and get every marker explained in plain language: what each value means,
how it compares with its reference interval, what looks urgent, how it changed since last time,
and answers to your own questions about the report — in English, Hindi or Odia.

Built for a hackathon as a full product: accounts, PDF upload, analysis engine, history,
comparison, trends, question answering and a regional-language layer.

> MediLens explains reports. It does not diagnose disease, prescribe medicine, or declare anyone
> healthy. Reference ranges vary by laboratory, age and sex. Always confirm with a qualified
> doctor.

## About

MediLens is a lab-report explainer. You upload a blood test PDF (or paste its text), and it reads
the markers, compares each one with its reference interval, and explains the result in plain
language — with the option to read everything in Hindi or Odia.

- **Live demo:** <https://medilens-zanm.onrender.com>
- **Demo account:** `demo@medilens.app` / `demo1234` (starts empty — upload any report to try it)
- **Hosting:** Render (free Web Service, Docker, Singapore region). The service sleeps after about
  15 minutes idle, so the first visit can take 30–50 seconds to wake up.
- **Database:** **Neon** serverless PostgreSQL (free tier). The app talks to it over the standard
  `DATABASE_URL` connection string; SQLite is used only when that variable is absent (local dev).

## What it does

| Area | Detail |
| --- | --- |
| Accounts | Email + password sign-in, PBKDF2 password hashes, bearer sessions, per-user reports. A demo account is seeded on first run. |
| Upload | Text-based PDF, TXT or CSV up to 10 MB, or paste the report text. Drag and drop, plus an optional sample-report picker that appears when sample files are present. |
| Extraction | Regex + a curated alias catalogue (43 tests) reads name, value, unit and the reported range, converts units, and keeps ambiguous lines out instead of guessing. |
| Analysis | Sex-aware reference intervals, high/low/urgent classification, deviation from range, health score, category rollup, insights and pattern detection. |
| Coverage | Lists core screening markers that this report did not test, and lines it could not read. |
| Explain | Plain-language explanation and "what usually helps" for every marker, with a full test library. |
| Compare | Two reports side by side: per-marker change, better/worse direction, score delta. |
| Trends | Per-marker history chart with the reference band drawn in. |
| Ask your report | Questions answered from the report's own values, reference ranges and the test library. Every answer cites its sources. |
| Languages | Hindi and Odia names, statuses, summaries and answers (the toggle in the top bar). |
| Safety | No diagnosis language, disclaimers throughout, urgent values called out explicitly. |

## Stack

- **Frontend:** React 18 + Vite, plain CSS, hand-built SVG charts (no chart library).
- **Backend:** Python 3.12, FastAPI, Uvicorn, Pydantic.
- **Data:** PostgreSQL on **Neon** (serverless Postgres) in production when `DATABASE_URL` is set;
  otherwise a local SQLite file — same queries, same schema.
- **PDF text:** `pypdf` (with `pdfplumber` as a fallback reader).
- **QA:** retrieval over the parsed report and catalogue (no external AI key required).
- **Deployment:** Docker image built by Render from the `Dockerfile` in this repo.

## Run it

```bash
bash run.sh
```

That creates a virtualenv, installs the Python and Node dependencies, builds the frontend and
serves everything on <http://localhost:3000> (override with `PORT=8080 bash run.sh`).
The FastAPI server serves the built React app, so there is only one process to run.

Demo account: **demo@medilens.app / demo1234** (or press *Explore the demo workspace*). It starts
with no reports — upload a PDF, TXT or CSV, or paste report text.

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

`Dockerfile` builds the React bundle and starts Uvicorn on `$PORT`; `render.yaml` describes the
same service if you prefer a Blueprint; `.dockerignore` keeps the image small. Any push to `main`
triggers a redeploy.

## Project layout

```
medilens/
├── README.md                 This file
├── Dockerfile                Multi-stage build: npm build of the frontend, then Uvicorn on $PORT
├── .dockerignore             Keeps node_modules, venvs, databases and screenshots out of the image
├── render.yaml               Render Blueprint for the free Docker web service
├── run.sh                    One-command local run: venv, pip, npm, vite build, uvicorn
│
├── backend/
│   ├── requirements.txt      Python dependencies (FastAPI, Uvicorn, pypdf, pdfplumber, psycopg, ...)
│   ├── app/
│   │   ├── __init__.py       Package marker
│   │   ├── main.py           FastAPI app: all /api routes, static hosting of the built frontend,
│   │   │                     startup table creation and demo-user seeding
│   │   ├── auth.py           PBKDF2 password hashing, bearer session tokens, current-user dependency
│   │   ├── db.py             Persistence layer: SQLite and PostgreSQL behind one interface,
│   │   │                     schema creation, users / reports / results queries
│   │   ├── extractor.py      Report text -> test results: line parsing, alias matching,
│   │   │                     unit handling, ambiguity detection
│   │   ├── analyzer.py       Classification, deviation, health score, category rollup, insights,
│   │   │                     coverage gaps, trend series
│   │   ├── catalogue.py      The 43-test library: aliases, units, reference intervals, copy
│   │   ├── units.py          Unit conversion helpers between report units and catalogue units
│   │   ├── qa.py             "Ask your report": retrieval over the parsed result + catalogue
│   │   └── i18n.py           Hindi and Odia names, statuses, summaries and answers
│   └── samples/              Optional sample lab reports (absent in this repo, so the picker hides)
│
└── frontend/
    ├── index.html            Vite entry HTML
    ├── package.json          React, Vite and build scripts
    ├── package-lock.json     Pinned frontend dependency versions
    ├── vite.config.js        Vite config with the /api dev proxy
    └── src/
        ├── main.jsx          React root
        ├── App.jsx           Router, auth guard, top bar and language switch
        ├── api.js            Fetch wrapper: token storage, JSON helpers, every API call
        ├── styles.css        Base design system: colours, layout, cards, tables
        ├── v2.css            Page-level styles for the report, compare, trends and ask views
        ├── components/
        │   ├── ReportView.jsx   Shared report renderer: score, categories, markers, explanations
        │   └── ScoreRing.jsx    SVG health-score ring
        └── pages/
            ├── Login.jsx        Sign in, register, demo workspace
            ├── Dashboard.jsx    Score summary, recent reports, category breakdown
            ├── Analyze.jsx      Upload / paste a report and run the analysis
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
- How text is turned into results → `backend/app/extractor.py`.
- Table schema or a database query → `backend/app/db.py`.
- Hindi / Odia wording → `backend/app/i18n.py`.
- Any screen → `frontend/src/pages/`, shared report UI → `frontend/src/components/`.

## API

All report endpoints need `Authorization: Bearer <token>`.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Service status and active database |
| POST | `/api/auth/register` | Create an account, returns a token |
| POST | `/api/auth/login` | Sign in |
| POST | `/api/auth/demo` | Sign in to the seeded demo workspace |
| POST | `/api/auth/logout` | Revoke the current token |
| GET | `/api/auth/me` | Current user |
| POST | `/api/reports/analyze` | Upload a PDF/TXT/CSV and analyse it |
| POST | `/api/reports/text` | Analyse pasted text |
| GET | `/api/reports` | Your report history |
| GET | `/api/reports/{id}?lang=hi` | One report, optionally localised |
| DELETE | `/api/reports/{id}` | Delete a report |
| POST | `/api/reports/{id}/ask` | Ask a question about one report |
| GET | `/api/compare?left=1&right=2` | Marker-by-marker comparison |
| GET | `/api/stats` | Dashboard numbers |
| GET | `/api/trends` | Per-marker time series |
| GET | `/api/tests?lang=or` | Test library |
| GET | `/api/samples`, `/api/samples/{id}` | Sample reports |
| POST | `/api/samples/{id}/load` | Analyse a sample into your account |

## Known limits

- Image-only reports are rejected: there is no OCR in this build, so upload the text PDF.
- Reference intervals are typical adult values from the catalogue; your laboratory may print
  different ones, and the report's own range is shown when it can be read.
- Hindi/Odia cover short factual strings (names, statuses, summaries, answers). Longer clinical
  explanations stay in English rather than being machine-translated.
- The health score is a visual summary of how many markers sit outside their intervals, not a
  medical assessment.
- The free Render service sleeps when idle, so the first request after a pause is slow.
