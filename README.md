# MediLens

Upload a lab report and get every marker explained in plain language: what each value means,
how it compares with its reference interval, what looks urgent, how it changed since last time,
and answers to your own questions about the report — in English, Hindi or Odia.

Built for a hackathon as a full product: accounts, PDF upload, analysis engine, history,
comparison, trends, question answering and a regional-language layer.

> MediLens explains reports. It does not diagnose disease, prescribe medicine, or declare anyone
> healthy. Reference ranges vary by laboratory, age and sex. Always confirm with a qualified
> doctor.

## What it does

| Area | Detail |
| --- | --- |
| Accounts | Email + password sign-in, PBKDF2 password hashes, bearer sessions, per-user reports. A demo account is seeded on first run. |
| Upload | Text-based PDF, TXT or CSV up to 10 MB, or paste the report text. Drag and drop, plus three sample reports. |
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
- **Data:** PostgreSQL when `DATABASE_URL` is set, otherwise a local SQLite file — same queries.
- **PDF text:** `pypdf`.
- **QA:** retrieval over the parsed report and catalogue (no external AI key required).

## Run it

```bash
bash run.sh
```

That creates a virtualenv, installs the Python and Node dependencies, builds the frontend and
serves everything on <http://localhost:3000> (override with `PORT=8080 bash run.sh`).
The FastAPI server serves the built React app, so there is only one process to run.

Demo account: **demo@medilens.app / demo1234** (or press *Explore the demo workspace*), preloaded
with three sample reports.

### PostgreSQL

```bash
export DATABASE_URL="postgresql://user:password@host:5432/medilens"
bash run.sh
```

Tables are created on startup, so an empty database is enough. Without `DATABASE_URL` the app
uses `backend/medilens.db`.

## Project layout

```
backend/
  app/
    main.py       API routes, static hosting, demo seeding
    auth.py       password hashing, sessions, current-user dependency
    db.py         SQLite + PostgreSQL persistence layer
    extractor.py  text -> test results, ambiguity detection
    analyzer.py   classification, scoring, insights, coverage, trends
    catalogue.py  43 tests: aliases, units, ranges, copy
    qa.py         report-grounded question answering
    i18n.py       Hindi and Odia names, statuses, summaries, answers
  samples/        three demo lab reports
frontend/
  src/pages/      Login, Dashboard, Analyze, Reports, ReportDetail, Compare, Trends, Ask, Library
  src/components/ ReportView, ScoreRing
run.sh
```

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
