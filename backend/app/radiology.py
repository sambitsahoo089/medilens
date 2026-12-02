"""Plain-language explanation of a typed CT or MRI report.

MediLens does not read scan pictures. This module reads the text a radiologist
typed — the clinical details, the technique, the Findings and the Impression —
and explains the words a report uses, in English, Hindi or Odia. It never names
a diagnosis of its own, never suggests treatment, and always says that only the
doctor who ordered the scan can interpret it.

The explanations below describe the *word*, not the patient: what "hypodensity"
or "pleural effusion" means in general, not what this person's scan shows.
"""

import re

from .i18n import normalise

# --------------------------------------------------------------------------- #
# What counts as an imaging report
# --------------------------------------------------------------------------- #

MODALITY_RE = re.compile(
    r"\b(?:mri|m\.r\.i\.?|magnetic\s+resonance|ct|c\.t\.?|computed\s+tomography)\b",
    re.I,
)

HEADERS = {
    "clinical": (
        "clinical indication",
        "clinical history",
        "clinical details",
        "indication",
        "history",
        "referring diagnosis",
    ),
    "technique": ("technique", "procedure", "protocol", "scan technique", "sequences"),
    "findings": (
        "findings",
        "observations",
        "observation",
        "radiological findings",
        "detailed findings",
        "examination findings",
        "imaging findings",
    ),
    "impression": ("impression", "impressions", "conclusion", "opinion", "diagnosis", "summary"),
}

# Lines that identify the patient or the study rather than describe the scan.
IDENTIFICATION_RE = re.compile(
    r"patient\s*name|patient\s*id|\bname\b\s*:|\bage\b\s*:|\bsex\b|\bgender\b|"
    r"referred\s+by|referring\s+doctor|ref(?:erred)?\s*:|hospital|clinic|"
    r"\buhid\b|\bmrn\b|\bpid\b|\bip\s*no\b|\bop\s*no\b|accession|study\s+(?:date|no)|"
    r"scan\s+date|report\s+date|date\s*:|\bdoa\b|\bdod\b|page\s+\d+|printed\s+on|"
    r"verified\s+by|reported\s+by|dr\.?\s|^\W*$",
    re.I,
)

BODY_PARTS = [
    (r"\bbrain\b|\bhead\b|\bcranial\b|\bcerebr|\bintracranial\b", "brain"),
    (r"\bpns\b|paranasal|\bsinus", "sinus"),
    (r"\bneck\b|\bthyroid\b|\blarynx\b", "neck"),
    (r"\bchest\b|\bthorax\b|\blung|\bpulmonary\b|\bmediastin", "chest"),
    (r"\babdomen\b|\babdominal\b|\bliver\b|\bkub\b|\brenal\b", "abdomen"),
    (r"\bpelvis\b|\bpelvic\b|prostate|\buterus\b|\bovary\b|\bovarian\b", "pelvis"),
    (r"cervical\s+spine|\blumbar\b|\bdorsal\b|\bthoracic\s+spine\b|\bspine\b|\bvertebr", "spine"),
    (r"\bknee\b|\bjoint\b|\bshoulder\b|\bhip\b|\bwrist\b|\bankle\b|\belbow\b", "joint"),
    (r"whole\s+body|\bpet[- ]?ct\b", "whole body"),
]

BODY_NAMES = {
    "en": {
        "brain": "brain",
        "sinus": "sinuses",
        "neck": "neck",
        "chest": "chest",
        "abdomen": "abdomen",
        "pelvis": "pelvis",
        "spine": "spine",
        "joint": "joint",
        "whole body": "whole body",
        "": "scanned area",
    },
    "hi": {
        "brain": "मस्तिष्क",
        "sinus": "साइनस",
        "neck": "गर्दन",
        "chest": "छाती",
        "abdomen": "पेट",
        "pelvis": "पेल्विस",
        "spine": "रीढ़",
        "joint": "जोड़",
        "whole body": "पूरा शरीर",
        "": "स्कैन किया गया हिस्सा",
    },
    "or": {
        "brain": "ମସ୍ତିଷ୍କ",
        "sinus": "ସାଇନସ",
        "neck": "ବେକ",
        "chest": "ଛାତି",
        "abdomen": "ପେଟ",
        "pelvis": "ପେଲଭିସ",
        "spine": "ମେରୁଦଣ୍ଡ",
        "joint": "ଗଣ୍ଠି",
        "whole body": "ସମସ୍ତ ଶରୀର",
        "": "ସ୍କାନ କରାଯାଇଥିବା ଅଂଶ",
    },
}

LABELS = {
    "en": {
        "findings": "Findings — what the radiologist saw",
        "impression": "Impression — the radiologist's conclusion",
        "clinical": "Clinical details given",
        "technique": "Technique",
        "terms": "Words in this report, explained",
        "questions": "Questions you can ask your doctor",
        "notice_title": "This is an explanation, not a diagnosis",
        "subtitle": "MediLens reads the typed text of this report only. It does not look at the scan pictures.",
        "empty_findings": "No separate Findings section was found in this report.",
        "empty_impression": "No separate Impression section was found in this report.",
        "fallback": "The report did not have clear Findings or Impression headings, so the text is shown as it was written.",
    },
    "hi": {
        "findings": "फाइंडिंग्स — रेडियोलॉजिस्ट ने क्या देखा",
        "impression": "इंप्रेशन — रेडियोलॉजिस्ट का निष्कर्ष",
        "clinical": "दी गई क्लिनिकल जानकारी",
        "technique": "तकनीक",
        "terms": "इस रिपोर्ट के शब्द, सरल भाषा में",
        "questions": "डॉक्टर से पूछे जा सकने वाले सवाल",
        "notice_title": "यह व्याख्या है, निदान नहीं",
        "subtitle": "मेडीलेंस केवल इस रिपोर्ट का टाइप किया हुआ टेक्स्ट पढ़ता है। यह स्कैन की तस्वीरें नहीं देखता।",
        "empty_findings": "इस रिपोर्ट में अलग फाइंडिंग्स सेक्शन नहीं मिला।",
        "empty_impression": "इस रिपोर्ट में अलग इंप्रेशन सेक्शन नहीं मिला।",
        "fallback": "रिपोर्ट में फाइंडिंग्स या इंप्रेशन के साफ़ शीर्षक नहीं थे, इसलिए टेक्स्ट वैसे ही दिखाया गया है।",
    },
    "or": {
        "findings": "ଫାଇଣ୍ଡିଂସ — ରେଡିଓଲୋଜିଷ୍ଟ କଣ ଦେଖିଲେ",
        "impression": "ଇମ୍ପ୍ରେସନ — ରେଡିଓଲୋଜିଷ୍ଟଙ୍କ ସିଦ୍ଧାନ୍ତ",
        "clinical": "ଦିଆଯାଇଥିବା କ୍ଲିନିକାଲ ସୂଚନା",
        "technique": "ଟେକନିକ",
        "terms": "ଏହି ରିପୋର୍ଟର ଶବ୍ଦ, ସରଳ ଭାଷାରେ",
        "questions": "ଡାକ୍ତରଙ୍କୁ ପଚାରିପାରିବା ପ୍ରଶ୍ନ",
        "notice_title": "ଏହା ବ୍ୟାଖ୍ୟା, ନିଦାନ ନୁହେଁ",
        "subtitle": "ମେଡିଲେନ୍ସ କେବଳ ଏହି ରିପୋର୍ଟର ଟାଇପ କରାଯାଇଥିବା ପାଠ୍ୟ ପଢ଼େ। ଏହା ସ୍କାନ ଛବି ଦେଖେ ନାହିଁ।",
        "empty_findings": "ଏହି ରିପୋର୍ଟରେ ଅଲଗା ଫାଇଣ୍ଡିଂସ ଅଂଶ ମିଳିଲା ନାହିଁ।",
        "empty_impression": "ଏହି ରିପୋର୍ଟରେ ଅଲଗା ଇମ୍ପ୍ରେସନ ଅଂଶ ମିଳିଲା ନାହିଁ।",
        "fallback": "ରିପୋର୍ଟରେ ଫାଇଣ୍ଡିଂସ କିମ୍ବା ଇମ୍ପ୍ରେସନର ସ୍ପଷ୍ଟ ଶୀର୍ଷକ ନଥିଲା, ତେଣୁ ପାଠ୍ୟ ଯେମିତି ଥିଲା ସେମିତି ଦେଖାଯାଇଛି।",
    },
}

NOTICES = {
    "en": (
        "MediLens explains the words in this typed report. It does not read the scan pictures, "
        "it cannot tell you what caused your symptoms, and it is not a diagnosis. Only the doctor "
        "who ordered this scan can interpret it for you — please take the full report to them."
    ),
    "hi": (
        "मेडीलेंस इस टाइप की गई रिपोर्ट के शब्दों को समझाता है। यह स्कैन की तस्वीरें नहीं पढ़ता, "
        "यह नहीं बता सकता कि आपके लक्षणों का कारण क्या है, और यह निदान नहीं है। इस स्कैन की "
        "व्याख्या केवल वही डॉक्टर कर सकते हैं जिन्होंने इसे करवाया — पूरी रिपोर्ट उन्हें दिखाएँ।"
    ),
    "or": (
        "ମେଡିଲେନ୍ସ ଏହି ଟାଇପ କରାଯାଇଥିବା ରିପୋର୍ଟର ଶବ୍ଦ ବୁଝାଏ। ଏହା ସ୍କାନ ଛବି ପଢ଼େ ନାହିଁ, "
        "ଆପଣଙ୍କ ଲକ୍ଷଣର କାରଣ କଣ ତାହା କହିପାରେ ନାହିଁ, ଓ ଏହା ନିଦାନ ନୁହେଁ। ଏହି ସ୍କାନର ବ୍ୟାଖ୍ୟା "
        "କେବଳ ସେହି ଡାକ୍ତର କରିପାରିବେ ଯିଏ ଏହା କରାଇଥିଲେ — ସମ୍ପୂର୍ଣ୍ଣ ରିପୋର୍ଟ ସେମାନଙ୍କୁ ଦେଖାନ୍ତୁ।"
    ),
}

QUESTIONS = {
    "en": [
        "What does this impression mean for the symptoms I came with?",
        "Does anything in this report need a repeat scan or another test, and when?",
        "Should any of these findings change my treatment or medicines?",
    ],
    "hi": [
        "इस इंप्रेशन का मेरे लक्षणों के लिए क्या अर्थ है?",
        "क्या इस रिपोर्ट में किसी चीज़ के लिए दोबारा स्कैन या दूसरी जाँच ज़रूरी है, और कब?",
        "क्या इन निष्कर्षों से मेरा इलाज या दवाइयाँ बदलनी चाहिए?",
    ],
    "or": [
        "ଏହି ଇମ୍ପ୍ରେସନର ମୋର ଲକ୍ଷଣ ପାଇଁ କଣ ଅର୍ଥ?",
        "ଏହି ରିପୋର୍ଟରେ କୌଣସି ଜିନିଷ ପାଇଁ ପୁନଃ ସ୍କାନ କିମ୍ବା ଅନ୍ୟ ପରୀକ୍ଷା ଦରକାର କି, କେବେ?",
        "ଏହି ଫଳାଫଳ ଯୋଗୁଁ ମୋର ଚିକିତ୍ସା କିମ୍ବା ଔଷଧ ବଦଳିବା ଉଚିତ କି?",
    ],
}

# --------------------------------------------------------------------------- #
# Glossary: the wording a typed report uses, explained without diagnosing
# --------------------------------------------------------------------------- #
# Each entry holds the pattern that finds the word in the report and the plain
# explanation in the three languages. Order matters: entries are offered in the
# order they are defined below.

from .radiology_terms_body import TERMS as TERMS_BODY
from .radiology_terms_neuro import TERMS as TERMS_NEURO

# Every word a typed report uses, explained once, in the three languages.
GLOSSARY = {**TERMS_NEURO, **TERMS_BODY}

GLOSSARY_RE = {
    key: re.compile(item["pattern"], re.I) for key, item in GLOSSARY.items()
}


# --------------------------------------------------------------------------- #
# Parsing
# --------------------------------------------------------------------------- #

def _clean(line):
    line = line.replace("\u2022", " ").replace("\uf0b7", " ")
    line = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line)
    return line.strip()


def detect_modality(text):
    match = MODALITY_RE.search(text or "")
    if not match:
        return ""
    token = match.group(0).lower()
    if token.startswith("m"):
        return "MRI"
    return "CT"


def detect_body(text):
    low = (text or "").lower()
    for pattern, key in BODY_PARTS:
        if re.search(pattern, low):
            return key
    return ""


def _header(line):
    """Return (section, remainder) when a line is a report heading."""
    stripped = _clean(line).strip(" :=-")
    if not stripped:
        return None, ""
    for section, names in HEADERS.items():
        for name in names:
            if stripped.lower() == name:
                return section, ""
            prefix = stripped.lower()
            for separator in (":", " -", " –"):
                if prefix.startswith(name + separator):
                    return section, _clean(stripped[len(name) + len(separator):])
    return None, ""


def _is_identification(line):
    stripped = _clean(line)
    if not stripped or len(stripped) < 3:
        return True
    if IDENTIFICATION_RE.search(stripped) and len(stripped) < 90:
        return True
    return False


def looks_like_imaging_report(text):
    """True when the text is a typed CT/MRI report rather than a lab result list."""
    text = text or ""
    if len(text.strip()) < 40 or not detect_modality(text):
        return False
    sections = set()
    for line in re.split(r"\r?\n", text):
        section, _ = _header(line)
        if section:
            sections.add(section)
    if {"findings", "impression"} & sections:
        return True
    # A report with no headings still counts when it clearly talks like one.
    return bool(re.search(r"radiologist|radiology|scan\s+(?:shows|reveals)|impression", text, re.I))


def parse(text):
    """Split a typed report into its clinical, technique, findings and impression parts."""
    lines = [_clean(line) for line in re.split(r"\r?\n", text or "")]
    lines = [line for line in lines if line]

    sections = {"clinical": [], "technique": [], "findings": [], "impression": []}
    current = None
    preamble = []

    for line in lines:
        section, rest = _header(line)
        if section:
            current = section
            if rest:
                sections[section].append(rest)
            continue
        if SIGNATURE_RE.search(line) and len(line) < 90:
            continue
        if current:
            sections[current].append(line)
        else:
            preamble.append(line)

    fallback = False
    if not sections["findings"] and not sections["impression"]:
        body = [line for line in preamble if not _is_identification(line)]
        sections["findings"] = body
        fallback = bool(body)

    if not sections["clinical"]:
        sections["clinical"] = [line for line in preamble if _is_identification(line) and ":" in line][:4]

    return {
        "modality": detect_modality(text),
        "body": detect_body(text),
        "sections": sections,
        "fallback": fallback,
    }


def matches(line):
    """Glossary keys mentioned in one line, most specific first."""
    found = []
    for key, pattern in GLOSSARY_RE.items():
        if pattern.search(line or ""):
            found.append(key)
    return found


SIGNATURE_RE = re.compile(
    r"^\W*(?:dr|doctor)\.?\s|radiodiagnosis|radiologist|consultant|^mbbs\b|\bmd\b|\bdnb\b|signature|end\s+of\s+report",
    re.I,
)


NEGATIVE_CLAUSE_RE = re.compile(r"\W*(?:no|without|negative for)\b", re.I)
NEGATIVE_KEYS = {"no_evidence", "no_abnormality", "normal_study"}


def _term_keys(line):
    """Words from one line that the report actually describes as present.

    A line is read clause by clause, so "No midline shift, but a small cyst is
    seen" explains the cyst and not a mass that the radiologist ruled out.
    """
    keys = []
    for clause in re.split(r"(?<=[.;])\s+|\bbut\b", line or ""):
        clause_keys = matches(clause)
        if not clause_keys:
            continue
        negative = "no_evidence" in clause_keys or bool(NEGATIVE_CLAUSE_RE.match(clause))
        kept = [key for key in clause_keys if not negative or key in NEGATIVE_KEYS]
        if negative and not kept:
            kept = ["no_evidence"]
        for key in kept:
            if key not in keys:
                keys.append(key)
    return keys


def _notes_for(line):
    """Explanations worth showing under one report line."""
    keys = _term_keys(line)
    if "no_abnormality" in keys:
        return ["no_abnormality"]
    return keys[:2]


def _entry(key, lang):
    term, plain = GLOSSARY[key][lang]
    return {"key": key, "term": term, "plain": plain}


# --------------------------------------------------------------------------- #
# Explanation
# --------------------------------------------------------------------------- #

def headline(text, lang="en"):
    """One-sentence title for the report card, in the requested language."""
    lang = normalise(lang)
    parsed = parse(text) if isinstance(text, str) else text
    modality = parsed["modality"] or "CT/MRI"
    body = BODY_NAMES[lang].get(parsed["body"], BODY_NAMES[lang][""])
    if lang == "hi":
        return f"{body} का {modality} स्कैन — रिपोर्ट की सरल व्याख्या"
    if lang == "or":
        return f"{body}ର {modality} ସ୍କାନ — ରିପୋର୍ଟର ସରଳ ବ୍ୟାଖ୍ୟା"
    if parsed["body"]:
        return f"{modality} scan of the {body} — report explained"
    return f"{modality} scan — report explained"


def explain(text, lang="en"):
    """Everything the report page needs, written in `lang`."""
    lang = normalise(lang)
    parsed = parse(text) if isinstance(text, str) else text
    labels = LABELS[lang]
    seen = []

    def annotate(lines, limit=None):
        items = []
        for line in lines[:limit] if limit else lines:
            # Every word found is explained once under "Words in this report",
            # even when the line only shows room for the two most useful notes.
            for key in _term_keys(line):
                if key not in seen:
                    seen.append(key)
            items.append(
                {
                    "text": line,
                    "notes": [GLOSSARY[key][lang][1] for key in _notes_for(line)],
                }
            )
        return items

    findings = annotate(parsed["sections"]["findings"])
    impression = annotate(parsed["sections"]["impression"])

    return {
        "headline": headline(parsed, lang),
        "modality": parsed["modality"] or "CT/MRI",
        "body": BODY_NAMES[lang].get(parsed["body"], BODY_NAMES[lang][""]),
        "labels": labels,
        "notice": NOTICES[lang],
        "clinical": " ".join(parsed["sections"]["clinical"]).strip(),
        "technique": " ".join(parsed["sections"]["technique"]).strip(),
        "findings": findings,
        "impression": impression,
        "fallback": parsed["fallback"],
        "terms": [_entry(key, lang) for key in seen[:12]],
        "questions": QUESTIONS[lang],
    }
