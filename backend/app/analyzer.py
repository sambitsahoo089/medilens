"""Interpret extracted results, score the report and write plain-language insights."""

from .catalogue import CATEGORY_ORDER, CRITICAL_RANGES, get_test, reference_range

SEVERITY_ORDER = {"critical": 0, "high": 1, "low": 2, "normal": 3, "unknown": 4}

# The markers a routine screening panel usually reports. Anything absent is
# listed as "not tested in this report" rather than treated as normal.
CORE_PANEL = [
    "hemoglobin", "wbc", "platelets", "glucose_fasting", "hba1c",
    "cholesterol_total", "ldl", "hdl", "triglycerides", "creatinine",
    "alt", "tsh",
]


def classify(test, value, sex=None):
    low, high = reference_range(test, sex)
    if value < low:
        return "low", low, high
    if value > high:
        return "high", low, high
    return "normal", low, high


def is_critical(test_key, value):
    band = CRITICAL_RANGES.get(test_key)
    if not band:
        return False
    if "low" in band and value <= band["low"]:
        return True
    if "high" in band and value >= band["high"]:
        return True
    return False


def _fmt(num):
    if num is None:
        return "–"
    if float(num) == int(num):
        return str(int(num))
    return f"{num:g}"


def _explanation(test, status):
    if status == "high":
        return test["high_note"]
    if status == "low":
        return test["low_note"]
    if status == "critical":
        base = test["high_note"] if test.get("_critical_side") == "high" else test["low_note"]
        return "This value is far outside the reference interval. " + base
    return f"Within the reference interval of {_fmt(test['_low'])}–{_fmt(test['_high'])} {test['unit']}."


def analyse(text, results, patient, ambiguities=None):
    """Build the full analysis payload for a parsed report."""
    sex = patient.get("sex")
    enriched = []
    for item in results:
        test = get_test(item["test_key"])
        if not test:
            continue
        status, low, high = classify(test, item["value"], sex)
        if status != "normal" and is_critical(item["test_key"], item["value"]):
            status = "critical"
        test_view = dict(test)
        test_view["_low"] = low
        test_view["_high"] = high
        test_view["_critical_side"] = "high" if item["value"] > high else "low"

        # Deviation as a fraction of the reference interval width.
        width = max(high - low, 1e-6)
        if item["value"] > high:
            deviation = (item["value"] - high) / width
        elif item["value"] < low:
            deviation = (low - item["value"]) / width
        else:
            deviation = 0.0

        enriched.append(
            {
                **item,
                "low": low,
                "high": high,
                "status": status,
                "deviation": round(deviation, 3),
                "about": test["about"],
                "explanation": _explanation(test_view, status),
                "tips": test["tips"],
            }
        )

    enriched.sort(key=lambda r: (SEVERITY_ORDER.get(r["status"], 9), r["category"], r["name"]))

    total = len(enriched)
    abnormal = [r for r in enriched if r["status"] in {"high", "low", "critical"}]
    critical = [r for r in enriched if r["status"] == "critical"]

    if total:
        weighted = sum(1.6 if r["status"] == "critical" else 1.0 for r in abnormal)
        score = round(100 - 90 * (weighted / total))
        score = max(15, min(100, score))
    else:
        score = None

    by_category = {}
    for row in enriched:
        bucket = by_category.setdefault(row["category"], {"total": 0, "abnormal": 0})
        bucket["total"] += 1
        if row["status"] != "normal":
            bucket["abnormal"] += 1

    summary = _build_summary(total, abnormal, critical, score)
    insights = _build_insights(enriched, abnormal, critical)

    present = {row["test_key"] for row in enriched}
    missing = []
    for key in CORE_PANEL:
        if key in present:
            continue
        test = get_test(key)
        if test:
            missing.append({"test_key": key, "name": test["name"], "category": test["category"]})

    return {
        "results": enriched,
        "missing": missing,
        "ambiguous": ambiguities or [],
        "health_score": score,
        "total_tests": total,
        "abnormal_count": len(abnormal),
        "critical_count": len(critical),
        "normal_count": total - len(abnormal),
        "categories": [
            {"name": name, **by_category[name]}
            for name in CATEGORY_ORDER
            if name in by_category
        ],
        "summary": summary,
        "insights": insights,
    }


def _build_summary(total, abnormal, critical, score):
    if total == 0:
        return (
            "We could not find any recognised lab values in this document. "
            "Try a text-based PDF report, or paste the results as text."
        )
    if not abnormal:
        return (
            f"All {total} detected markers are inside their reference ranges. "
            "That is a reassuring result — keep up your usual check-ups."
        )

    sentence = f"{len(abnormal)} of {total} detected markers are outside their reference range"
    if critical:
        sentence += (
            f", and {len(critical)} of those are far outside it and deserve a prompt conversation with a doctor"
        )
    if total - len(abnormal):
        sentence += f". The other {total - len(abnormal)} look normal"
    sentence += "."

    if score is not None and score >= 85:
        sentence += " Overall the report is mostly reassuring."
    elif score is not None and score >= 65:
        sentence += " A few areas are worth discussing at your next appointment."
    else:
        sentence += " Several areas need medical attention soon."
    return sentence


def _build_insights(enriched, abnormal, critical):
    insights = []

    if critical:
        insights.append(
            {
                "level": "critical",
                "title": "Values needing urgent attention",
                "body": ", ".join(f"{r['name']} ({_fmt(r['value'])} {r['unit']})" for r in critical)
                + " are far outside the reference interval. Please contact a doctor rather than waiting.",
            }
        )

    for row in [r for r in abnormal if r["status"] != "critical"][:6]:
        direction = "above" if row["status"] == "high" else "below"
        insights.append(
            {
                "level": "warning",
                "title": f"{row['name']} is {direction} range",
                "body": f"{_fmt(row['value'])} {row['unit']} against a reference of "
                f"{_fmt(row['low'])}–{_fmt(row['high'])} {row['unit']}. {row['explanation']} {row['tips']}",
            }
        )

    # Category-level patterns worth calling out.
    lipid_flags = [r for r in enriched if r["category"] == "Lipid Profile" and r["status"] == "high"]
    if len(lipid_flags) >= 2:
        insights.append(
            {
                "level": "info",
                "title": "Lipid pattern",
                "body": "Several lipid markers are raised together, which is a pattern doctors often treat as a single heart-health picture.",
            }
        )

    anemia_flags = [
        r for r in enriched
        if r["test_key"] in {"hemoglobin", "mcv", "ferritin", "iron"} and r["status"] == "low"
    ]
    if len(anemia_flags) >= 2:
        insights.append(
            {
                "level": "info",
                "title": "Possible iron-deficiency pattern",
                "body": "Low hemoglobin together with low iron markers often points to iron deficiency. Iron studies usually confirm it.",
            }
        )

    sugar_flags = [r for r in enriched if r["test_key"] in {"hba1c", "glucose_fasting"} and r["status"] == "high"]
    if sugar_flags:
        insights.append(
            {
                "level": "info",
                "title": "Blood-sugar follow-up",
                "body": "A raised sugar marker is best confirmed with a repeat fasting glucose and HbA1c before any conclusion.",
            }
        )

    if not abnormal:
        insights.append(
            {
                "level": "good",
                "title": "Nothing flagged",
                "body": "No marker crossed its reference interval. Routine annual screening is still worthwhile.",
            }
        )

    return insights


def aggregate_trends(reports):
    """Group the same test across reports into time series."""
    series = {}
    for report in reports:
        for row in report["results"]:
            key = row["test_key"]
            entry = series.setdefault(
                key,
                {
                    "test_key": key,
                    "name": row["name"],
                    "unit": row["unit"],
                    "category": row["category"],
                    "low": row["low"],
                    "high": row["high"],
                    "points": [],
                },
            )
            entry["points"].append(
                {
                    "report_id": report["id"],
                    "date": report["created_at"],
                    "value": row["value"],
                    "status": row["status"],
                }
            )
    for entry in series.values():
        entry["points"].sort(key=lambda p: p["date"])
        entry["change"] = (
            round(entry["points"][-1]["value"] - entry["points"][0]["value"], 3)
            if len(entry["points"]) > 1
            else None
        )
    return sorted(series.values(), key=lambda s: s["name"])
