#!/usr/bin/env bash
# MediLens — one command to install and run the whole app.
set -e
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
. .venv/bin/activate
pip install -q -r backend/requirements.txt

if [ ! -d frontend/node_modules ]; then
  (cd frontend && npm install --no-audit --no-fund)
fi
(cd frontend && npm run build)

cd backend
exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-3000}"
