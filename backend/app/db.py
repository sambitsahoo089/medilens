"""Persistence for MediLens.

SQLite is the default so the project runs anywhere with zero setup. Set
DATABASE_URL (postgresql://user:pass@host/db) and the exact same queries run
against PostgreSQL, which is what the deployment uses.
"""

import json
import os
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
USE_POSTGRES = DATABASE_URL.startswith(("postgres://", "postgresql://"))
DB_PATH = Path(os.environ.get("MEDILENS_DB", Path(__file__).parent.parent / "medilens.db"))

SQLITE_SCHEMA = [
    """CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TEXT NOT NULL
    )""",
    """CREATE TABLE IF NOT EXISTS sessions (
        token TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        created_at TEXT NOT NULL,
        expires_at TEXT NOT NULL
    )""",
    """CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        filename TEXT NOT NULL,
        patient_name TEXT,
        patient_age INTEGER,
        patient_sex TEXT,
        report_date TEXT,
        created_at TEXT NOT NULL,
        raw_text TEXT NOT NULL,
        source TEXT NOT NULL DEFAULT 'upload',
        health_score INTEGER,
        total_tests INTEGER NOT NULL DEFAULT 0,
        abnormal_count INTEGER NOT NULL DEFAULT 0,
        critical_count INTEGER NOT NULL DEFAULT 0,
        summary TEXT,
        insights TEXT,
        image_data TEXT
    )""",
    """CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        report_id INTEGER NOT NULL REFERENCES reports(id) ON DELETE CASCADE,
        test_key TEXT NOT NULL,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        value REAL NOT NULL,
        unit TEXT,
        low REAL,
        high REAL,
        status TEXT NOT NULL,
        explanation TEXT
    )""",
]

INDEXES = [
    "CREATE INDEX IF NOT EXISTS idx_results_report ON results(report_id)",
    "CREATE INDEX IF NOT EXISTS idx_results_test ON results(test_key)",
    "CREATE INDEX IF NOT EXISTS idx_reports_user ON reports(user_id)",
]

PG_SCHEMA = [
    """CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TEXT NOT NULL
    )""",
    """CREATE TABLE IF NOT EXISTS sessions (
        token TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        created_at TEXT NOT NULL,
        expires_at TEXT NOT NULL
    )""",
    """CREATE TABLE IF NOT EXISTS reports (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        filename TEXT NOT NULL,
        patient_name TEXT,
        patient_age INTEGER,
        patient_sex TEXT,
        report_date TEXT,
        created_at TEXT NOT NULL,
        raw_text TEXT NOT NULL,
        source TEXT NOT NULL DEFAULT 'upload',
        health_score INTEGER,
        total_tests INTEGER NOT NULL DEFAULT 0,
        abnormal_count INTEGER NOT NULL DEFAULT 0,
        critical_count INTEGER NOT NULL DEFAULT 0,
        summary TEXT,
        insights TEXT,
        image_data TEXT
    )""",
    """CREATE TABLE IF NOT EXISTS results (
        id SERIAL PRIMARY KEY,
        report_id INTEGER NOT NULL REFERENCES reports(id) ON DELETE CASCADE,
        test_key TEXT NOT NULL,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        value DOUBLE PRECISION NOT NULL,
        unit TEXT,
        low DOUBLE PRECISION,
        high DOUBLE PRECISION,
        status TEXT NOT NULL,
        explanation TEXT
    )""",
]


def _sql(query):
    return query.replace("?", "%s") if USE_POSTGRES else query


def connect():
    if USE_POSTGRES:
        import psycopg
        from psycopg.rows import dict_row

        return psycopg.connect(DATABASE_URL, row_factory=dict_row)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _rows(cursor):
    return [dict(row) for row in cursor.fetchall()]


def fetch_all(query, params=()):
    with connect() as conn:
        if USE_POSTGRES:
            cursor = conn.cursor()
            cursor.execute(_sql(query), params)
            rows = _rows(cursor)
            cursor.close()
            return rows
        return [dict(row) for row in conn.execute(_sql(query), params).fetchall()]


def fetch_one(query, params=()):
    rows = fetch_all(query, params)
    return rows[0] if rows else None


def execute(query, params=()):
    """Run a write statement and return the number of affected rows."""
    with connect() as conn:
        if USE_POSTGRES:
            cursor = conn.cursor()
            cursor.execute(_sql(query), params)
            affected = cursor.rowcount
            cursor.close()
        else:
            affected = conn.execute(_sql(query), params).rowcount
        conn.commit()
        return affected


def insert(query, params=()):
    """Insert a row and return its new primary key."""
    with connect() as conn:
        if USE_POSTGRES:
            cursor = conn.cursor()
            cursor.execute(_sql(query) + " RETURNING id", params)
            new_id = cursor.fetchone()["id"]
            cursor.close()
        else:
            new_id = conn.execute(_sql(query), params).lastrowid
        conn.commit()
        return new_id


def init_db():
    schema = PG_SCHEMA if USE_POSTGRES else SQLITE_SCHEMA
    with connect() as conn:
        cursor = conn.cursor() if USE_POSTGRES else conn
        for statement in schema:
            cursor.execute(statement)
        if USE_POSTGRES:
            cursor.close()
        conn.commit()

    if not USE_POSTGRES:
        # Databases created before accounts existed need the new column.
        columns = {row["name"] for row in fetch_all("PRAGMA table_info(reports)")}
        if "user_id" not in columns:
            execute("ALTER TABLE reports ADD COLUMN user_id INTEGER")
        if "image_data" not in columns:
            execute("ALTER TABLE reports ADD COLUMN image_data TEXT")
    else:
        # PostgreSQL databases created before the scan viewer existed need it too.
        execute("ALTER TABLE reports ADD COLUMN IF NOT EXISTS image_data TEXT")

    for statement in INDEXES:
        execute(statement)


# --------------------------------------------------------------------------- #
# Users and sessions
# --------------------------------------------------------------------------- #

def create_user(name, email, password_hash):
    return insert(
        "INSERT INTO users (name, email, password_hash, created_at) VALUES (?,?,?,?)",
        (name, email.lower(), password_hash, now_iso()),
    )


def get_user_by_email(email):
    return fetch_one("SELECT * FROM users WHERE email = ?", (email.lower(),))


def get_user(user_id):
    row = fetch_one("SELECT id, name, email, created_at FROM users WHERE id = ?", (user_id,))
    return row


def create_session(user_id, token, days=14):
    expires = datetime.now(timezone.utc) + timedelta(days=days)
    execute(
        "INSERT INTO sessions (token, user_id, created_at, expires_at) VALUES (?,?,?,?)",
        (token, user_id, now_iso(), expires.isoformat(timespec="seconds")),
    )
    return token


def get_session(token):
    return fetch_one("SELECT * FROM sessions WHERE token = ?", (token,))


def delete_session(token):
    return execute("DELETE FROM sessions WHERE token = ?", (token,))


# --------------------------------------------------------------------------- #
# Reports
# --------------------------------------------------------------------------- #

def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _row_to_report(report_id, row):
    results = fetch_all("SELECT * FROM results WHERE report_id = ? ORDER BY id", (report_id,))
    return {
        "id": row["id"],
        "user_id": row["user_id"],
        "filename": row["filename"],
        "patient": {
            "name": row["patient_name"],
            "age": row["patient_age"],
            "sex": row["patient_sex"],
        },
        "report_date": row["report_date"],
        "created_at": row["created_at"],
        "source": row["source"],
        "health_score": row["health_score"],
        "total_tests": row["total_tests"],
        "abnormal_count": row["abnormal_count"],
        "critical_count": row["critical_count"],
        "summary": row["summary"],
        "insights": json.loads(row["insights"]) if row["insights"] else [],
        "image": row["image_data"],
        "results": results,
    }


def save_report(
    filename,
    raw_text,
    analysis,
    patient,
    report_date,
    source="upload",
    user_id=None,
    image_data=None,
):
    report_id = insert(
        """INSERT INTO reports (user_id, filename, patient_name, patient_age, patient_sex,
            report_date, created_at, raw_text, source, health_score, total_tests,
            abnormal_count, critical_count, summary, insights, image_data)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (
            user_id,
            filename,
            patient.get("name"),
            patient.get("age"),
            patient.get("sex"),
            report_date,
            now_iso(),
            raw_text,
            source,
            analysis["health_score"],
            analysis["total_tests"],
            analysis["abnormal_count"],
            analysis["critical_count"],
            analysis["summary"],
            json.dumps(analysis["insights"]),
            image_data,
        ),
    )
    for row in analysis["results"]:
        insert(
            """INSERT INTO results (report_id, test_key, name, category, value, unit,
                low, high, status, explanation)
               VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (
                report_id,
                row["test_key"],
                row["name"],
                row["category"],
                row["value"],
                row["unit"],
                row["low"],
                row["high"],
                row["status"],
                row["explanation"],
            ),
        )
    return get_report(report_id, user_id)


def list_reports(user_id=None, limit=100):
    if user_id is None:
        rows = fetch_all(
            "SELECT * FROM reports ORDER BY created_at DESC, id DESC LIMIT ?", (limit,)
        )
    else:
        rows = fetch_all(
            "SELECT * FROM reports WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT ?",
            (user_id, limit),
        )
    reports = []
    for row in rows:
        item = dict(row)
        item.pop("raw_text", None)
        item.pop("image_data", None)
        item["insights"] = json.loads(item["insights"]) if item["insights"] else []
        item["patient"] = {
            "name": item.pop("patient_name"),
            "age": item.pop("patient_age"),
            "sex": item.pop("patient_sex"),
        }
        reports.append(item)
    return reports


def get_report(report_id, user_id=None):
    row = fetch_one("SELECT * FROM reports WHERE id = ?", (report_id,))
    if not row:
        return None
    if user_id is not None and row["user_id"] not in (None, user_id):
        return None
    report = _row_to_report(report_id, row)
    report["raw_text"] = row["raw_text"]
    return report


def delete_report(report_id, user_id=None):
    if user_id is None:
        return execute("DELETE FROM reports WHERE id = ?", (report_id,)) > 0
    return execute("DELETE FROM reports WHERE id = ? AND user_id = ?", (report_id, user_id)) > 0


def count_reports(user_id=None):
    if user_id is None:
        row = fetch_one("SELECT COUNT(*) AS n FROM reports")
    else:
        row = fetch_one("SELECT COUNT(*) AS n FROM reports WHERE user_id = ?", (user_id,))
    return row["n"] if row else 0


def stats(user_id=None):
    report_filter = "" if user_id is None else " AND p.user_id = ?"
    params = () if user_id is None else (user_id,)
    reports = count_reports(user_id)
    total = fetch_one(
        "SELECT COUNT(*) AS n FROM results r JOIN reports p ON p.id = r.report_id "
        "WHERE 1=1" + report_filter,
        params,
    )
    abnormal = fetch_one(
        "SELECT COUNT(*) AS n FROM results r JOIN reports p ON p.id = r.report_id "
        "WHERE r.status != 'normal'" + report_filter,
        params,
    )
    latest = fetch_one(
        "SELECT id, health_score, created_at FROM reports p WHERE 1=1"
        + report_filter
        + " ORDER BY created_at DESC, id DESC LIMIT 1",
        params,
    )
    top = fetch_all(
        "SELECT r.name, COUNT(*) AS occurrences FROM results r "
        "JOIN reports p ON p.id = r.report_id WHERE r.status != 'normal'"
        + report_filter
        + " GROUP BY r.name ORDER BY occurrences DESC LIMIT 5",
        params,
    )
    categories = fetch_all(
        "SELECT r.category, COUNT(*) AS total, "
        "SUM(CASE WHEN r.status != 'normal' THEN 1 ELSE 0 END) AS abnormal "
        "FROM results r JOIN reports p ON p.id = r.report_id WHERE 1=1"
        + report_filter
        + " GROUP BY r.category ORDER BY total DESC",
        params,
    )
    return {
        "reports": reports,
        "results": total["n"] if total else 0,
        "abnormal": abnormal["n"] if abnormal else 0,
        "latest_report_id": latest["id"] if latest else None,
        "latest_score": latest["health_score"] if latest else None,
        "top_abnormal": top,
        "categories": categories,
        "storage": "postgresql" if USE_POSTGRES else "sqlite",
    }
