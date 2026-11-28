"""SQLite persistence for reports and their interpreted results."""

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(os.environ.get("MEDILENS_DB", Path(__file__).parent.parent / "medilens.db"))

SCHEMA = """
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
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
    insights TEXT
);

CREATE TABLE IF NOT EXISTS results (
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
);

CREATE INDEX IF NOT EXISTS idx_results_report ON results(report_id);
CREATE INDEX IF NOT EXISTS idx_results_test ON results(test_key);
"""


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connect() as conn:
        conn.executescript(SCHEMA)


def _row_to_report(conn, row):
    results = conn.execute(
        "SELECT * FROM results WHERE report_id = ? ORDER BY id", (row["id"],)
    ).fetchall()
    return {
        "id": row["id"],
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
        "results": [dict(r) for r in results],
    }


def save_report(filename, raw_text, analysis, patient, report_date, source="upload"):
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with connect() as conn:
        cursor = conn.execute(
            """INSERT INTO reports (filename, patient_name, patient_age, patient_sex,
                report_date, created_at, raw_text, source, health_score, total_tests,
                abnormal_count, critical_count, summary, insights)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                filename,
                patient.get("name"),
                patient.get("age"),
                patient.get("sex"),
                report_date,
                created_at,
                raw_text,
                source,
                analysis["health_score"],
                analysis["total_tests"],
                analysis["abnormal_count"],
                analysis["critical_count"],
                analysis["summary"],
                json.dumps(analysis["insights"]),
            ),
        )
        report_id = cursor.lastrowid
        conn.executemany(
            """INSERT INTO results (report_id, test_key, name, category, value, unit,
                low, high, status, explanation)
               VALUES (?,?,?,?,?,?,?,?,?,?)""",
            [
                (
                    report_id,
                    r["test_key"],
                    r["name"],
                    r["category"],
                    r["value"],
                    r["unit"],
                    r["low"],
                    r["high"],
                    r["status"],
                    r["explanation"],
                )
                for r in analysis["results"]
            ],
        )
        conn.commit()
    return get_report(report_id)


def list_reports(limit=100):
    with connect() as conn:
        rows = conn.execute(
            "SELECT * FROM reports ORDER BY created_at DESC, id DESC LIMIT ?", (limit,)
        ).fetchall()
        reports = []
        for row in rows:
            item = dict(row)
            item.pop("raw_text", None)
            item["insights"] = json.loads(item["insights"]) if item["insights"] else []
            item["patient"] = {
                "name": item.pop("patient_name"),
                "age": item.pop("patient_age"),
                "sex": item.pop("patient_sex"),
            }
            reports.append(item)
        return reports


def get_report(report_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM reports WHERE id = ?", (report_id,)).fetchone()
        if not row:
            return None
        report = _row_to_report(conn, row)
        report["raw_text"] = row["raw_text"]
        return report


def delete_report(report_id):
    with connect() as conn:
        cursor = conn.execute("DELETE FROM reports WHERE id = ?", (report_id,))
        conn.commit()
        return cursor.rowcount > 0


def stats():
    with connect() as conn:
        reports = conn.execute("SELECT COUNT(*) AS n FROM reports").fetchone()["n"]
        results = conn.execute("SELECT COUNT(*) AS n FROM results").fetchone()["n"]
        abnormal = conn.execute(
            "SELECT COUNT(*) AS n FROM results WHERE status != 'normal'"
        ).fetchone()["n"]
        latest = conn.execute(
            "SELECT id, health_score, created_at FROM reports ORDER BY created_at DESC, id DESC LIMIT 1"
        ).fetchone()
        top = conn.execute(
            """SELECT name, COUNT(*) AS occurrences FROM results
               WHERE status != 'normal' GROUP BY test_key
               ORDER BY occurrences DESC LIMIT 5"""
        ).fetchall()
        categories = conn.execute(
            """SELECT category, COUNT(*) AS total,
                      SUM(CASE WHEN status != 'normal' THEN 1 ELSE 0 END) AS abnormal
               FROM results GROUP BY category ORDER BY total DESC"""
        ).fetchall()
    return {
        "reports": reports,
        "results": results,
        "abnormal": abnormal,
        "latest_report_id": latest["id"] if latest else None,
        "latest_score": latest["health_score"] if latest else None,
        "top_abnormal": [dict(r) for r in top],
        "categories": [dict(r) for r in categories],
    }
