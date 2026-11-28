"""Regional-language layer: marker names, status words, summaries and Q&A phrases.

English is the source language; Hindi (hi) and Odia (or) are translated copies
of the short, factual strings MediLens shows. Longer medical explanations stay
in English on purpose: the project does not machine-translate clinical advice.
"""

LANGS = ["en", "hi", "or"]
LANG_LABELS = {"en": "English", "hi": "हिन्दी", "or": "ଓଡ଼ିଆ"}

STATUS_LABELS = {
    "en": {"normal": "Normal", "high": "High", "low": "Low", "critical": "Urgent"},
    "hi": {"normal": "सामान्य", "high": "अधिक", "low": "कम", "critical": "तुरंत ध्यान दें"},
    "or": {"normal": "ସ୍ୱାଭାବିକ", "high": "ଅଧିକ", "low": "କମ", "critical": "ତୁରନ୍ତ ଧ୍ୟାନ ଦିଅନ୍ତୁ"},
}

NAMES = {
    "hi": {
        "hemoglobin": "हीमोग्लोबिन",
        "hematocrit": "हेमेटोक्रिट",
        "rbc": "लाल रक्त कोशिका (RBC)",
        "wbc": "श्वेत रक्त कोशिका (WBC)",
        "platelets": "प्लेटलेट्स",
        "mcv": "एमसीवी (औसत कोशिका आयतन)",
        "mch": "एमसीएच",
        "neutrophils": "न्यूट्रोफिल",
        "lymphocytes": "लिम्फोसाइट",
        "eosinophils": "ईोसिनोफिल",
        "esr": "ईएसआर",
        "glucose_fasting": "खाली पेट शुगर",
        "glucose_random": "रैंडम शुगर",
        "hba1c": "एचबीए1सी",
        "creatinine": "क्रिएटिनिन",
        "bun": "यूरिया नाइट्रोजन (BUN)",
        "uric_acid": "यूरिक एसिड",
        "sodium": "सोडियम",
        "potassium": "पोटैशियम",
        "chloride": "क्लोराइड",
        "calcium": "कैल्शियम",
        "cholesterol_total": "कुल कोलेस्ट्रॉल",
        "ldl": "एलडीएल कोलेस्ट्रॉल",
        "hdl": "एचडीएल कोलेस्ट्रॉल",
        "triglycerides": "ट्राइग्लिसराइड",
        "vldl": "वीएलडीएल कोलेस्ट्रॉल",
        "alt": "एएलटी (SGPT)",
        "ast": "एएसटी (SGOT)",
        "alp": "क्षारीय फॉस्फेटेज",
        "bilirubin_total": "कुल बिलीरुबिन",
        "bilirubin_direct": "डायरेक्ट बिलीरुबिन",
        "total_protein": "कुल प्रोटीन",
        "albumin": "एल्ब्यूमिन",
        "tsh": "टीएसएच",
        "t3": "टी3",
        "t4": "टी4",
        "vitamin_d": "विटामिन डी",
        "vitamin_b12": "विटामिन बी12",
        "ferritin": "फेरिटिन",
        "iron": "सीरम आयरन",
        "crp": "सीआरपी",
        "troponin": "ट्रोपोनिन",
        "psa": "पीएसए",
    },
    "or": {
        "hemoglobin": "ହିମୋଗ୍ଲୋବିନ",
        "hematocrit": "ହେମାଟୋକ୍ରିଟ",
        "rbc": "ଲାଲ ରକ୍ତ କଣିକା (RBC)",
        "wbc": "ଶ୍ୱେତ ରକ୍ତ କଣିକା (WBC)",
        "platelets": "ପ୍ଲେଟଲେଟ୍ସ",
        "mcv": "ଏମସିଭି",
        "mch": "ଏମସିଏଚ",
        "neutrophils": "ନିଉଟ୍ରୋଫିଲ",
        "lymphocytes": "ଲିମ୍ଫୋସାଇଟ",
        "eosinophils": "ଇଓସିନୋଫିଲ",
        "esr": "ଇଏସଆର",
        "glucose_fasting": "ଉପବାସ ରକ୍ତ ଶର୍କରା",
        "glucose_random": "ରାଣ୍ଡମ ଶର୍କରା",
        "hba1c": "ଏଚବିଏ୧ସି",
        "creatinine": "କ୍ରିଏଟିନିନ",
        "bun": "ୟୁରିଆ ନାଇଟ୍ରୋଜେନ",
        "uric_acid": "ୟୁରିକ ଏସିଡ",
        "sodium": "ସୋଡିଅମ",
        "potassium": "ପଟାସିଅମ",
        "chloride": "କ୍ଲୋରାଇଡ",
        "calcium": "କାଲସିଅମ",
        "cholesterol_total": "ସମୁଦାୟ କୋଲେଷ୍ଟ୍ରଲ",
        "ldl": "ଏଲଡିଏଲ କୋଲେଷ୍ଟ୍ରଲ",
        "hdl": "ଏଚଡିଏଲ କୋଲେଷ୍ଟ୍ରଲ",
        "triglycerides": "ଟ୍ରାଇଗ୍ଲିସରାଇଡ",
        "vldl": "ଭିଏଲଡିଏଲ କୋଲେଷ୍ଟ୍ରଲ",
        "alt": "ଏଏଲଟି (SGPT)",
        "ast": "ଏଏସଟି (SGOT)",
        "alp": "କ୍ଷାରୀୟ ଫସଫେଟେଜ",
        "bilirubin_total": "ସମୁଦାୟ ବିଲିରୁବିନ",
        "bilirubin_direct": "ଡାଇରେକ୍ଟ ବିଲିରୁବିନ",
        "total_protein": "ସମୁଦାୟ ପ୍ରୋଟିନ",
        "albumin": "ଆଲବୁମିନ",
        "tsh": "ଟିଏସଏଚ",
        "t3": "ଟି୩",
        "t4": "ଟି୪",
        "vitamin_d": "ଭିଟାମିନ ଡି",
        "vitamin_b12": "ଭିଟାମିନ ବି୧୨",
        "ferritin": "ଫେରିଟିନ",
        "iron": "ସେରମ ଆୟରନ",
        "crp": "ସିଆରପି",
        "troponin": "ଟ୍ରୋପୋନିନ",
        "psa": "ପିଏସଏ",
    },
}

DIRECTION = {
    "en": {"high": "above the reference range", "low": "below the reference range", "normal": "inside the reference range"},
    "hi": {"high": "संदर्भ सीमा से अधिक", "low": "संदर्भ सीमा से कम", "normal": "संदर्भ सीमा के भीतर"},
    "or": {"high": "ସନ୍ଦର୍ଭ ସୀମାରୁ ଅଧିକ", "low": "ସନ୍ଦର୍ଭ ସୀମାରୁ କମ", "normal": "ସନ୍ଦର୍ଭ ସୀମା ଭିତରେ"},
}

DISCLAIMER = {
    "en": "This is an explanation of your report, not a diagnosis. Reference ranges differ between laboratories — please confirm anything that worries you with a doctor.",
    "hi": "यह आपकी रिपोर्ट की व्याख्या है, कोई निदान नहीं। संदर्भ सीमाएँ हर लैब में अलग होती हैं — किसी भी चिंता के लिए डॉक्टर से सलाह लें।",
    "or": "ଏହା ଆପଣଙ୍କ ରିପୋର୍ଟର ବ୍ଯାଖ୍ୟା, ନିଦାନ ନୁହେଁ। ସନ୍ଦର୍ଭ ସୀମା ପ୍ରତ୍ଯେକ ଲାବରେଟୋରୀରେ ଅଲଗା ହୋଇଥାଏ — ଚିନ୍ତା ଥିଲେ ଡାକ୍ତରଙ୍କ ସହ ପରାମର୍ଶ କରନ୍ତୁ।",
}

PHRASES = {
    "en": {
        "all_normal": "All {total} detected markers are inside their reference ranges.",
        "some_abnormal": "{abnormal} of {total} detected markers are outside their reference range.",
        "critical": "{critical} of them are far outside and need prompt medical review.",
        "no_values": "No recognised lab values were found in this document.",
        "value_line": "{name} is {value} {unit}, which is {direction} ({low}–{high} {unit}).",
        "normal_value_line": "{name} is {value} {unit}, inside the reference range of {low}–{high} {unit}.",
        "urgent_title": "Urgent markers",
        "flagged_title": "Markers outside range",
        "score_line": "MediLens score: {score} out of 100.",
        "not_understood": "I could only answer questions about values found in this report. Try naming a marker such as hemoglobin, LDL or TSH.",
        "no_marker": "{name} is not in this report.",
        "tips_label": "What usually helps",
        "about_label": "What it measures",
    },
    "hi": {
        "all_normal": "पाई गई सभी {total} जाँच संदर्भ सीमा के भीतर हैं।",
        "some_abnormal": "{total} में से {abnormal} जाँच संदर्भ सीमा से बाहर हैं।",
        "critical": "इनमें से {critical} सीमा से बहुत दूर हैं और तुरंत डॉक्टर से मिलना चाहिए।",
        "no_values": "इस दस्तावेज़ में कोई पहचानी गई जाँच नहीं मिली।",
        "value_line": "{name} {value} {unit} है, जो {direction} है (सामान्य {low}–{high} {unit})।",
        "normal_value_line": "{name} {value} {unit} है, जो सामान्य सीमा {low}–{high} {unit} के भीतर है।",
        "urgent_title": "तुरंत ध्यान देने वाली जाँच",
        "flagged_title": "सीमा से बाहर जाँच",
        "score_line": "मेडीलेंस स्कोर: 100 में से {score}।",
        "not_understood": "मैं केवल इस रिपोर्ट में दी गई जाँचों के बारे में उत्तर दे सकता हूँ। हीमोग्लोबिन, एलडीएल या टीएसएच जैसा नाम पूछें।",
        "no_marker": "{name} इस रिपोर्ट में नहीं है।",
        "tips_label": "सामान्य रूप से क्या मदद करता है",
        "about_label": "यह क्या मापता है",
    },
    "or": {
        "all_normal": "ଚିହ୍ନଟ ହୋଇଥିବା ସମସ୍ତ {total} ମାର୍କର ସନ୍ଦର୍ଭ ସୀମା ଭିତରେ ଅଛି।",
        "some_abnormal": "{total} ମଧ୍ୟରୁ {abnormal} ମାର୍କର ସନ୍ଦର୍ଭ ସୀମା ବାହାରେ ଅଛି।",
        "critical": "ଏଥିମଧ୍ୟରୁ {critical} ଅତି ଦୂରରେ ଅଛି ଏବଂ ଶୀଘ୍ର ଡାକ୍ତରଙ୍କ ସହ ପରାମର୍ଶ ଆବଶ୍ୟକ।",
        "no_values": "ଏହି ଡକ୍ୟୁମେଣ୍ଟରେ କୌଣସି ଜଣାଶୁଣା ଲାବ ମୂଲ୍ୟ ମିଳିଲା ନାହିଁ।",
        "value_line": "{name} {value} {unit} ଅଛି, ଯାହା {direction} ({low}–{high} {unit})।",
        "normal_value_line": "{name} {value} {unit} ଅଛି, ଯାହା ସନ୍ଦର୍ଭ ସୀମା {low}–{high} {unit} ଭିତରେ ଅଛି।",
        "urgent_title": "ତୁରନ୍ତ ଧ୍ୟାନ ଆବଶ୍ୟକ କରୁଥିବା ମାର୍କର",
        "flagged_title": "ସୀମା ବାହାରେ ଥିବା ମାର୍କର",
        "score_line": "ମେଡିଲେନ୍ସ ସ୍କୋର: ୧୦୦ ମଧ୍ୟରୁ {score}।",
        "not_understood": "ମୁଁ କେବଳ ଏହି ରିପୋର୍ଟରେ ଥିବା ମୂଲ୍ୟ ବିଷୟରେ ଉତ୍ତର ଦେଇପାରେ। ହିମୋଗ୍ଲୋବିନ, ଏଲଡିଏଲ କିମ୍ବା ଟିଏସଏଚ ଭଳି ନାମ ପଚାରନ୍ତୁ।",
        "no_marker": "{name} ଏହି ରିପୋର୍ଟରେ ନାହିଁ।",
        "tips_label": "ସାଧାରଣତଃ କଣ ସାହାଯ୍ୟ କରେ",
        "about_label": "ଏହା କଣ ମାପେ",
    },
}


def normalise(lang):
    return lang if lang in LANGS else "en"


def phrase(lang, key, **values):
    text = PHRASES[normalise(lang)][key]
    return text.format(**values) if values else text


def local_name(test_key, fallback, lang):
    lang = normalise(lang)
    if lang == "en":
        return fallback
    return NAMES.get(lang, {}).get(test_key, fallback)


def status_label(status, lang):
    lang = normalise(lang)
    return STATUS_LABELS[lang].get(status, status.title())


def direction_label(status, lang):
    return DIRECTION[normalise(lang)].get(status, status)


def summary(total, abnormal, critical, score, lang):
    lang = normalise(lang)
    if not total:
        return phrase(lang, "no_values")
    parts = []
    if abnormal == 0:
        parts.append(phrase(lang, "all_normal", total=total))
    else:
        parts.append(phrase(lang, "some_abnormal", total=total, abnormal=abnormal))
        if critical:
            parts.append(phrase(lang, "critical", critical=critical))
    if score is not None:
        parts.append(phrase(lang, "score_line", score=score))
    if lang != "en":
        parts.append(DISCLAIMER[lang])
    return " ".join(parts)


def localise_report(report, lang):
    """Return a copy of a report payload with localised summary, names and statuses."""
    lang = normalise(lang)
    if lang == "en":
        return report
    localised = dict(report)
    localised["lang"] = lang
    localised["summary"] = summary(
        report.get("total_tests") or 0,
        report.get("abnormal_count") or 0,
        report.get("critical_count") or 0,
        report.get("health_score"),
        lang,
    )
    localised["results"] = [
        {
            **row,
            "name": local_name(row["test_key"], row["name"], lang),
            "status_label": status_label(row["status"], lang),
        }
        for row in report.get("results", [])
    ]
    localised["status_labels"] = STATUS_LABELS[lang]
    return localised
