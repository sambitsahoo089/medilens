"""Turn raw lab-report text into structured test results.

The extraction is deliberately rule-based (regex + a curated alias and
reference catalogue) so the whole pipeline runs offline, deterministically,
and can be reasoned about during a demo.
"""

import re

from .catalogue import CONVERSIONS, build_alias_index, get_test
from .units import COUNT_CONVERSIONS

ALIAS_INDEX = build_alias_index()

# A number, optionally with a comparator, followed by an optional unit.
VALUE_RE = re.compile(r"([<>]=?)?\s*(\d+(?:\.\d+)?)")
RANGE_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:-|–|—|to)\s*(\d+(?:\.\d+)?)")
UNIT_RE = re.compile(r"[A-Za-zµ%][A-Za-z0-9µ%^/\.\*°]*")
DATE_RE = re.compile(r"\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2})\b")
# "Age: 34", "Age / Sex 34 / Male" and "Age/Sex: 34/M" all appear in real reports.
AGE_RE = re.compile(r"\b(?:age|aged)\b\s*(?:/\s*sex)?\s*[:\-]?\s*(\d{1,3})\b", re.IGNORECASE)
SEX_RE = re.compile(r"\b(?:sex|gender)\b[^\n]{0,12}?\b(male|female|m|f)\b", re.IGNORECASE)
NAME_RE = re.compile(
    r"\b(?:patient\s*name|name|patient)\s*[:\-]?\s+([A-Za-z][A-Za-z .']{2,60})",
    re.IGNORECASE,
)

# Words that should never be read as a unit.
UNIT_STOPWORDS = {
    "h", "l", "high", "low", "normal", "nl", "n", "abnormal", "abn",
    "result", "reference", "range", "ref", "flag", "flagh", "flagl",
}

# Values that a naive parser often grabs by mistake (ages, phone numbers,
# lab id numbers). Anything above this is implausible for a lab result.
MAX_PLAUSIBLE = 1_500_000

NUMPY_LINE_SKIP = re.compile(
    r"(patient|address|phone|mobile|reg\.?\s*no|invoice|bill|uhid|mrn|report\s*date|collected|received|printed)",
    re.IGNORECASE,
)

# Derived or computed lines that borrow a marker's name but are a different
# number ("Non-HDL Cholesterol", "LDL/HDL Ratio", "LDL Cholesterol, calculated").
# VLDL stays: it is a real catalogue marker with its own range.
DERIVED_LINE_SKIP = re.compile(r"(non[\s-]?hdl|\bratio\b|\bcalculated\b)", re.IGNORECASE)


def extract_patient(text):
    """Pick out the patient header details when the report includes them."""
    patient = {}
    match = NAME_RE.search(text)
    if match:
        # Labels such as "Age" or "Sex" often sit on the same line.
        candidate = re.split(
            r"\b(?:age|sex|gender|dob|date|mrn|uhid|reg|sample|report)\b",
            match.group(1),
            flags=re.IGNORECASE,
        )[0]
        candidate = re.sub(r"[^A-Za-z .'-]", " ", candidate).strip(" .:-")
        if len(candidate) >= 3 and not NUMPY_LINE_SKIP.search(candidate):
            patient["name"] = " ".join(w.capitalize() for w in candidate.split())
    match = AGE_RE.search(text)
    if match:
        age = int(match.group(1))
        if 0 < age < 120:
            patient["age"] = age
    match = SEX_RE.search(text)
    if match:
        value = match.group(1).lower()
        patient["sex"] = "male" if value in {"male", "m"} else "female"
    return patient


def extract_report_date(text):
    match = DATE_RE.search(text)
    return match.group(1) if match else None


def _find_test(line_lower):
    """Find the earliest catalogue alias in the line (longest alias wins)."""
    best = None
    for alias, key in ALIAS_INDEX:
        idx = line_lower.find(alias)
        if idx == -1:
            continue
        if idx > 0 and line_lower[idx - 1].isalnum():
            continue
        end = idx + len(alias)
        if end < len(line_lower) and line_lower[end].isalnum():
            continue
        # Prefer the left-most match; at the same position prefer longer alias.
        if best is None or idx < best[0] or (idx == best[0] and end > best[1]):
            best = (idx, end, key)
        if idx == 0:
            break
    return best


# Rows printed with one table cell per line put the value, unit and reference
# range on lines of their own, right under the test name.
NUM_LINE_RE = re.compile(
    r"^(?P<cmp>[<>]=?)?\s*(?P<num>\d+(?:\.\d+)?)\s*(?P<unit>[A-Za-zµ%][A-Za-z0-9µ%^/\.\*°]*)?$"
)
RANGE_LINE_RE = re.compile(
    r"^(?P<low>\d+(?:\.\d+)?)\s*(?:-|–|—|to)\s*(?P<high>\d+(?:\.\d+)?)\s*(?P<unit>[A-Za-zµ%][A-Za-z0-9µ%^/\.\*°]*)?$"
)
NAME_ONLY_MAX = 60
NUMBERED_LINE_RE = re.compile(r"^\d{1,2}\s*[.)]\s")


def _clean_line(line):
    """Collapse spacing and drop thousands separators so "4,900" reads as 4900."""
    line = re.sub(r"\s+", " ", line).strip()
    return re.sub(r"(?<=\d),(?=\d{3}\b)", "", line)


def _is_unit_token(token):
    return bool(token) and not token.isdigit() and token.lower() not in UNIT_STOPWORDS


def _vertical_rows(lines):
    """Read table rows whose cells were extracted one per line.

    A PDF text layer often yields "Hemoglobin" / "15.3" / "g/dL" / "13.0 - 17.0"
    on four consecutive lines. Only lines that are nothing but a test name are
    considered, and reading stops at the next test name, so a name is never
    paired with another row's value.
    """
    rows = {}
    for idx, line in enumerate(lines):
        if not line or len(line) > NAME_ONLY_MAX:
            continue
        if NUMPY_LINE_SKIP.search(line) or DERIVED_LINE_SKIP.search(line):
            continue
        if NUMBERED_LINE_RE.match(line):
            continue
        hit = _find_test(line.lower())
        if not hit:
            continue
        _, end, key = hit
        # The name has to be the whole line (not "Hemoglobin 15.3 g/dL").
        # A short qualifier such as "Value (HCT)" or ", Serum" is still a name.
        qualifier = line[end:].strip(" :|.-")
        if qualifier and (any(ch.isdigit() for ch in qualifier) or len(qualifier) > 20):
            continue
        if key in rows:
            continue
        test = get_test(key)
        if not test:
            continue

        value = comparator = unit = None
        reported_range = None
        for nxt in lines[idx + 1: idx + 5]:
            if not nxt:
                continue
            if len(nxt) > NAME_ONLY_MAX or _find_test(nxt.lower()):
                break
            range_match = RANGE_LINE_RE.match(nxt)
            if range_match:
                if reported_range is None:
                    reported_range = [
                        float(range_match.group("low")),
                        float(range_match.group("high")),
                    ]
                continue
            num_match = NUM_LINE_RE.match(nxt)
            if num_match:
                if value is not None:
                    continue
                comparator = num_match.group("cmp") or ""
                value = float(num_match.group("num"))
                candidate = num_match.group("unit")
                if _is_unit_token(candidate):
                    unit = candidate
                continue
            if value is not None and unit is None and _is_unit_token(nxt):
                unit = nxt

        if value is None or value > MAX_PLAUSIBLE:
            continue

        value, unit, factor = _convert(key, value, unit, test["unit"])
        if reported_range and factor != 1:
            reported_range = [round(low * factor, 4) for low in reported_range]
        value = round(value, 4 if value < 10 else 2)
        if value == int(value):
            value = float(int(value))
        rows[key] = {
            "test_key": key,
            "name": test["name"],
            "value": value,
            "unit": unit,
            "reported_range": reported_range,
            "comparator": comparator,
            "category": test["category"],
        }
    return rows


def _extract_unit(segment):
    for token in UNIT_RE.findall(segment):
        cleaned = token.strip(" .,:")
        if not cleaned:
            continue
        if cleaned.lower() in UNIT_STOPWORDS:
            continue
        if cleaned.isdigit():
            continue
        return cleaned
    return None


def _unit_key(unit):
    """Normalise a unit for lookup: no spaces, lower case, u for µ."""
    return re.sub(r"\s+", "", unit).lower().replace("µ", "u").replace("μ", "u")


def _convert(key, value, unit, catalogue_unit):
    """Convert a reported value into the catalogue unit when we know how.

    Returns (value, unit, factor) so a printed reference range can be moved to
    the same unit (3.35 lakh/cumm and 1.5 - 4.5 must not be shown side by side
    with 335000 cells/µL).
    """
    if not unit:
        return value, catalogue_unit, 1
    if _unit_key(unit) == _unit_key(catalogue_unit):
        return value, catalogue_unit, 1
    table = {**COUNT_CONVERSIONS.get(key, {}), **CONVERSIONS.get(key, {})}
    factor = table.get(unit) or table.get(unit.lower()) or table.get(_unit_key(unit))
    if factor:
        return value * factor, catalogue_unit, factor
    return value, unit, 1


def extract_results(text):
    """Return a list of test result dicts found in the report text."""
    found = {}
    lines = [_clean_line(ln) for ln in text.splitlines()]

    for line in lines:
        if not line or len(line) < 4:
            continue
        if NUMPY_LINE_SKIP.search(line) or DERIVED_LINE_SKIP.search(line):
            continue
        # Numbered explanatory lists ("1. Hb / HCT: dehydration") are not results.
        if NUMBERED_LINE_RE.match(line):
            continue
        line_normalised = line
        line_lower = line_normalised.lower()
        hit = _find_test(line_lower)
        if not hit:
            continue
        _, end, key = hit
        test = get_test(key)
        if not test:
            continue

        rest = line_normalised[end:]
        # Allow a colon / separators between the name and the value.
        rest = re.sub(r"^[\s:=\-–—|]+", "", rest)
        value_match = VALUE_RE.search(rest)
        if not value_match:
            continue

        comparator = value_match.group(1) or ""
        try:
            value = float(value_match.group(2))
        except ValueError:
            continue
        if value > MAX_PLAUSIBLE:
            continue

        after_value = rest[value_match.end():]
        # "40 - 80" / "13.0 - 17.0" is a reference range, never a result: do not
        # take its lower bound as the patient's value.
        if re.match(r"^\s*(?:-|–|—|to)\s*\d", after_value, re.IGNORECASE):
            continue
        range_match = RANGE_RE.search(after_value)
        reported_range = None
        if range_match:
            reported_range = [float(range_match.group(1)), float(range_match.group(2))]
            unit_segment = after_value[: range_match.start()]
        else:
            unit_segment = after_value

        raw_unit = _extract_unit(unit_segment)
        value, unit, factor = _convert(key, value, raw_unit, test["unit"])
        if reported_range and factor != 1:
            reported_range = [round(low * factor, 4) for low in reported_range]
        value = round(value, 4 if value < 10 else 2)
        if value == int(value):
            value = float(int(value))

        if key in found:
            continue

        found[key] = {
            "test_key": key,
            "name": test["name"],
            "value": value,
            "unit": unit,
            "reported_range": reported_range,
            "comparator": comparator,
            "category": test["category"],
        }

    # Rows that arrived one cell per line still deserve a reading.
    for key, row in _vertical_rows(lines).items():
        found.setdefault(key, row)

    return list(found.values())


SAMPLE_HINTS = [
    "hemoglobin", "wbc", "platelet", "glucose", "cholesterol", "creatinine",
    "tsh", "bilirubin", "alt", "ast",
]


def extract_ambiguities(text):
    """Lines that name a known test but whose value cannot be trusted."""
    ambiguous = []
    lines = [_clean_line(ln) for ln in text.splitlines()]
    # Names that the cell-per-line reader could pair with a value are not ambiguous.
    vertical = _vertical_rows(lines)
    for line in lines:
        if len(line) < 4 or NUMPY_LINE_SKIP.search(line):
            continue
        if NUMBERED_LINE_RE.match(line):
            continue
        words = line.split()
        # Sentences ("... red cells, white cells and platelets, and is used to
        # screen for anaemia") and multi-word section headings ("DIFFERENTIAL
        # LEUCOCYTE COUNT") name a marker without ever being a result row.
        if len(words) > 12:
            continue
        if len(words) > 1 and line.isupper() and not any(ch.isdigit() for ch in line):
            continue
        normalised = line
        hit = _find_test(normalised.lower())
        if not hit:
            continue
        _, end, key = hit
        test = get_test(key)
        if not test or key in vertical:
            continue
        rest = re.sub(r"^[\s:=\-–—|]+", "", normalised[end:])
        if re.fullmatch(
            r"[^\d]*\d+(?:\.\d+)?\s*(?:-|–|—|to)\s*\d+(?:\.\d+)?", rest, re.IGNORECASE
        ):
            ambiguous.append(
                {
                    "test_key": key,
                    "name": test["name"],
                    "line": line[:140],
                    "reason": "Only the unit and reference range were readable here; the result value is not in this PDF's text layer.",
                }
            )
            continue
        match = VALUE_RE.search(rest)
        if not match:
            ambiguous.append(
                {
                    "test_key": key,
                    "name": test["name"],
                    "line": line[:140],
                    "reason": "Named in the report but no numeric value could be read.",
                }
            )
            continue
        try:
            value = float(match.group(2))
        except ValueError:
            value = None
        if value is None or value > MAX_PLAUSIBLE:
            ambiguous.append(
                {
                    "test_key": key,
                    "name": test["name"],
                    "line": line[:140],
                    "reason": "The value looks implausible, so it was left out of the analysis.",
                }
            )
    return ambiguous[:25]


def looks_like_lab_report(text):
    """Reject text that clearly is not a lab report."""
    if not text or len(text.strip()) < 20:
        return False
    lowered = text.lower()
    hits = sum(1 for hint in SAMPLE_HINTS if hint in lowered)
    return hits >= 2
