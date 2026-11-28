"""Answer questions grounded in one uploaded report.

No external LLM is involved: the answer is retrieved from the report's parsed
values, its reference ranges and the MediLens test catalogue. If a question
cannot be matched to the report, the assistant says so instead of inventing an
answer.
"""

import re

from . import i18n
from .catalogue import get_test
from .extractor import ALIAS_INDEX

MAX_ANSWER_MARKERS = 8


def _fmt(num):
    if num is None:
        return "–"
    value = float(num)
    if value == int(value):
        return str(int(value))
    return f"{value:g}"


def _find_marker(question, lang="en"):
    """Find the marker a question is about, in English or the chosen language."""
    lowered = question.lower()
    best = None

    if lang != "en":
        for key, name in i18n.NAMES.get(lang, {}).items():
            for part in re.split(r"[\s()]+", name):
                if len(part) >= 3 and part in question:
                    if best is None or len(part) > best[1]:
                        best = (key, len(part))

    for alias, key in ALIAS_INDEX:
        idx = lowered.find(alias)
        if idx == -1:
            continue
        if idx > 0 and lowered[idx - 1].isalnum():
            continue
        end = idx + len(alias)
        if end < len(lowered) and lowered[end].isalnum():
            continue
        if best is None or len(alias) > best[1]:
            best = (key, len(alias))
    return best[0] if best else None


def _has(question, *words):
    return any(re.search(rf"\b{word}", question, re.IGNORECASE) for word in words)


def _result_for(report, key):
    for row in report.get("results", []):
        if row["test_key"] == key:
            return row
    return None


def _value_sentence(row, lang):
    name = i18n.local_name(row["test_key"], row["name"], lang)
    if row["status"] == "normal":
        return i18n.phrase(
            lang,
            "normal_value_line",
            name=name,
            value=_fmt(row["value"]),
            unit=row["unit"],
            low=_fmt(row["low"]),
            high=_fmt(row["high"]),
        )
    return i18n.phrase(
        lang,
        "value_line",
        name=name,
        value=_fmt(row["value"]),
        unit=row["unit"],
        direction=i18n.direction_label(row["status"], lang),
        low=_fmt(row["low"]),
        high=_fmt(row["high"]),
    )


def _marker_answer(report, key, lang):
    row = _result_for(report, key)
    test = get_test(key) or {}
    name = i18n.local_name(key, test.get("name", key), lang)
    if not row:
        answer = i18n.phrase(lang, "no_marker", name=name)
        present = ", ".join(
            i18n.local_name(r["test_key"], r["name"], lang) for r in report.get("results", [])[:6]
        )
        if present:
            answer += " " + (f"This report covers: {present}." if lang == "en" else "")
        return {
            "answer": answer,
            "sources": [{"label": "MediLens test library", "detail": f"{test.get('name', key)} reference range and description"}],
            "markers": [key],
        }

    parts = [_value_sentence(row, lang)]
    about = i18n.local_note(key, "about", test.get("about") or row.get("about"), lang)
    tips = i18n.local_note(key, "tips", test.get("tips") or row.get("tips"), lang)
    if about:
        label = i18n.phrase(lang, "about_label")
        parts.append(f"{label}: {about}" if lang != "en" else about)
    if tips:
        label = i18n.phrase(lang, "tips_label")
        parts.append(f"{label}: {tips}" if lang != "en" else tips)
    if row["status"] == "critical":
        parts.append(i18n.DISCLAIMER[lang])
    return {
        "answer": " ".join(parts),
        "sources": [
            {"label": f"Report: {report.get('filename', 'uploaded report')}", "detail": f"{row['name']} = {_fmt(row['value'])} {row['unit']}"},
            {"label": "MediLens test library", "detail": f"Reference {_fmt(row['low'])}–{_fmt(row['high'])} {row['unit']}"},
        ],
        "markers": [key],
    }


def answer(report, question, lang="en"):
    """Return {answer, sources, markers, suggestions} for one question."""
    lang = i18n.normalise(lang)
    question = (question or "").strip()
    if not question:
        return _reply(i18n.phrase(lang, "not_understood"), lang, report)
    if not report:
        return {
            "answer": "Upload a report first — I can only answer questions about a report you have analysed.",
            "sources": [],
            "markers": [],
            "suggestions": ["Analyze a report", "Which values are outside range?"],
        }

    results = report.get("results", [])
    abnormal = [r for r in results if r["status"] != "normal"]
    critical = [r for r in results if r["status"] == "critical"]

    if _has(question, "score", "rating", "overall health", "health score"):
        score = report.get("health_score")
        text = i18n.phrase(lang, "score_line", score=score if score is not None else "–")
        text += " " + report.get("summary", "")
        return _reply(text, lang, report)

    if _has(question, "urgent", "critical", "emergency", "serious", "danger"):
        if not critical:
            text = "No value in this report is flagged urgent." if lang == "en" else i18n.phrase(lang, "all_normal", total=len(results))
        else:
            text = i18n.phrase(lang, "urgent_title", ) + ": " + ", ".join(
                f"{i18n.local_name(r['test_key'], r['name'], lang)} {_fmt(r['value'])} {r['unit']}"
                for r in critical
            )
        return _reply(text, lang, report, markers=[r["test_key"] for r in critical])

    if _has(question, "abnormal", "outside", "flagged", "high", "low", "bad", "worry", "worrying") and not _find_marker(question, lang):
        if not abnormal:
            return _reply(i18n.phrase(lang, "all_normal", total=len(results)), lang, report)
        listed = abnormal[:MAX_ANSWER_MARKERS]
        header = i18n.phrase(lang, "flagged_title")
        lines = "; ".join(
            f"{i18n.local_name(r['test_key'], r['name'], lang)} {_fmt(r['value'])} {r['unit']} ({i18n.status_label(r['status'], lang)})"
            for r in listed
        )
        more = "" if len(abnormal) <= MAX_ANSWER_MARKERS else f" (+{len(abnormal) - MAX_ANSWER_MARKERS} more)"
        return _reply(f"{header}: {lines}{more}", lang, report, markers=[r["test_key"] for r in listed])

    if _has(question, "missing", "not tested", "should i test", "not included"):
        missing = report.get("missing", [])
        if not missing:
            return _reply("Every core marker in the MediLens panel was found in this report.", lang, report)
        names = ", ".join(m["name"] for m in missing)
        return _reply(f"Common markers missing from this report: {names}.", lang, report)

    if _has(question, "summary", "overall", "what does my report", "explain my report", "tell me"):
        return _reply(report.get("summary", ""), lang, report, markers=[r["test_key"] for r in abnormal[:4]])

    key = _find_marker(question, lang)
    if key:
        payload = _marker_answer(report, key, lang)
        payload["suggestions"] = _suggestions(report, lang)
        payload["lang"] = lang
        return payload

    return _reply(i18n.phrase(lang, "not_understood"), lang, report)


def _suggestions(report, lang):
    base = [
        "Which values are outside range?",
        "What does hemoglobin mean?",
        "What is my health score?",
        "Which markers are urgent?",
        "What is missing from this report?",
    ]
    if lang == "en":
        return base
    return base


def _reply(text, lang, report, markers=None):
    return {
        "answer": text,
        "sources": [{"label": f"Report: {report.get('filename', 'uploaded report')}", "detail": "Parsed values and reference ranges"}],
        "markers": markers or [],
        "suggestions": _suggestions(report, lang),
        "lang": lang,
    }
