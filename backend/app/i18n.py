"""Regional-language layer: marker names, status words, summaries and Q&A phrases.

English is the source language; Hindi (hi) and Odia (or) are translated copies
of the short, factual strings MediLens shows. Longer medical explanations stay
in English on purpose: the project does not machine-translate clinical advice.
"""

from .notes_hi import NOTES as NOTES_HI
from .notes_or import NOTES as NOTES_OR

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
        "monocytes": "मोनोसाइट",
        "basophils": "बेसोफिल",
        "mchc": "एमसीएचसी",
        "rdw_cv": "आरडीडब्ल्यू-सीवी",
        "mpv": "एमपीवी",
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
        "monocytes": "ମୋନୋସାଇଟ",
        "basophils": "ବେସୋଫିଲ",
        "mchc": "ଏମସିଏଚସି",
        "rdw_cv": "ଆରଡିଡବ୍ଲୁ-ସିଭି",
        "mpv": "ଏମପିଭି",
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

# Copy for the CBC markers added after notes_hi / notes_or were written.
# These five live here so the two large notes modules stay untouched.
EXTRA_NOTES = {
    "hi": {
        "monocytes": {
            "about": "श्वेत कोशिकाएँ जो मृत ऊतक साफ़ करती हैं और संक्रमण के बारे में प्रतिरक्षा प्रणाली को सतर्क करती हैं।",
            "high": "बढ़ा हुआ मोनोसाइट प्रतिशत हाल के या चल रहे संक्रमण के बाद दिख सकता है और अक्सर दूसरी कोशिकाओं के बदलाव के साथ आता है।",
            "low": "थोड़ा कम मोनोसाइट प्रतिशत अकेले आमतौर पर महत्वपूर्ण नहीं होता।",
            "tips": "इसे कुल WBC संख्या और बाकी डिफरेंशियल प्रतिशत के साथ समझें।",
        },
        "basophils": {
            "about": "सबसे कम पाई जाने वाली श्वेत कोशिका, जो एलर्जी प्रतिक्रियाओं से जुड़ी है।",
            "high": "बढ़े हुए बेसोफिल कम देखने को मिलते हैं; इन्हें एलर्जी या रक्त संबंधी इतिहास के साथ देखा जाता है।",
            "low": "कम या शून्य बेसोफिल अधिकतर लोगों में सामान्य होता है।",
            "tips": "यह मान मुख्यतः तब मायने रखता है जब कई अन्य संख्याएँ भी असामान्य हों।",
        },
        "mchc": {
            "about": "हर लाल रक्त कोशिका के अंदर हीमोग्लोबिन की सघनता।",
            "high": "अधिक MCHC स्फेरोसाइटोसिस या गलत तरीके से अधिक पढ़े गए हीमोग्लोबिन के साथ दिख सकता है।",
            "low": "कम MCHC आमतौर पर आयरन की कमी से होने वाले एनीमिया के साथ होता है।",
            "tips": "इसे MCV और MCH के साथ समझें; तीनों मिलकर लाल कोशिकाओं का चित्र बताते हैं।",
        },
        "rdw_cv": {
            "about": "लाल रक्त कोशिकाओं के आकार में कितना अंतर है, इसका माप।",
            "high": "बढ़ा RDW बताता है कि लाल कोशिकाओं के आकार अलग-अलग हैं, जो आयरन, बी12 या फोलेट की कमी में जल्दी दिख सकता है।",
            "low": "कम RDW का अर्थ है कोशिकाएँ बहुत समान हैं और यह आमतौर पर चिंता की बात नहीं है।",
            "tips": "RDW बढ़ना और MCV घटना साथ-साथ आयरन की कमी की ओर संकेत करता है।",
        },
        "mpv": {
            "about": "आपके प्लेटलेट्स का औसत आकार।",
            "high": "बड़े प्लेटलेट्स तब दिख सकते हैं जब शरीर अधिक प्लेटलेट्स बना रहा हो, जैसे प्लेटलेट कम होने या सूजन के बाद।",
            "low": "छोटे प्लेटलेट्स तब दिख सकते हैं जब प्लेटलेट बनना कम हो।",
            "tips": "MPV मुख्यतः प्लेटलेट संख्या के साथ मायने रखता है, अकेले नहीं।",
        },
    },
    "or": {
        "monocytes": {
            "about": "ମୃତ ତନ୍ତୁ ସଫା କରୁଥିବା ଓ ସଂକ୍ରମଣ ବିଷୟରେ ରୋଗ ପ୍ରତିରୋଧକ ଶକ୍ତିକୁ ସୂଚନା ଦେଉଥିବା ଶ୍ୱେତ କଣିକା।",
            "high": "ଅଧିକ ମୋନୋସାଇଟ ପ୍ରତିଶତ ନିକଟ କିମ୍ବା ଚାଲୁଥିବା ସଂକ୍ରମଣ ପରେ ଦେଖାଯାଇପାରେ ଏବଂ ଅନ୍ୟ କଣିକା ପରିବର୍ତ୍ତନ ସହ ଆସିଥାଏ।",
            "low": "ସାମାନ୍ୟ କମ ମୋନୋସାଇଟ ପ୍ରତିଶତ ଏକାକୀ ସାଧାରଣତଃ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ ନୁହେଁ।",
            "tips": "ଏହାକୁ ସମୁଦାୟ WBC ସଂଖ୍ୟା ଓ ଅନ୍ୟ ଡିଫରେନ୍ସିଆଲ ପ୍ରତିଶତ ସହ ବୁଝନ୍ତୁ।",
        },
        "basophils": {
            "about": "ସବୁଠାରୁ କମ ଦେଖାଯାଉଥିବା ଶ୍ୱେତ କଣିକା, ଯାହା ଆଲର୍ଜି ପ୍ରତିକ୍ରିୟା ସହ ଜଡ଼ିତ।",
            "high": "ଅଧିକ ବେସୋଫିଲ କମ ଦେଖାଯାଏ; ଏହାକୁ ଆଲର୍ଜି କିମ୍ବା ରକ୍ତ ସମ୍ବନ୍ଧୀୟ ଇତିହାସ ସହ ଦେଖାଯାଏ।",
            "low": "କମ କିମ୍ବା ଶୂନ୍ୟ ବେସୋଫିଲ ଅଧିକାଂଶ ଲୋକଙ୍କର ସ୍ୱାଭାବିକ।",
            "tips": "ଏହି ମୂଲ୍ୟ ମୁଖ୍ୟତଃ ସେତେବେଳେ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ ଯେତେବେଳେ ଅନେକ ସଂଖ୍ୟା ମଧ୍ୟ ଅସ୍ୱାଭାବିକ ହୁଏ।",
        },
        "mchc": {
            "about": "ପ୍ରତ୍ୟେକ ଲାଲ ରକ୍ତ କଣିକା ଭିତରେ ହିମୋଗ୍ଲୋବିନର ଘନତା।",
            "high": "ଅଧିକ MCHC ସ୍ଫେରୋସାଇଟୋସିସ କିମ୍ବା ଭୁଲ ଭାବରେ ଅଧିକ ପଢ଼ାଯାଇଥିବା ହିମୋଗ୍ଲୋବିନ ସହ ଦେଖାଯାଇପାରେ।",
            "low": "କମ MCHC ସାଧାରଣତଃ ଆୟରନ ଅଭାବ ଆନିମିଆ ସହ ଥାଏ।",
            "tips": "ଏହାକୁ MCV ଓ MCH ସହ ବୁଝନ୍ତୁ; ତିନି ମିଶି ଲାଲ କଣିକାର ଚିତ୍ର ଦିଏ।",
        },
        "rdw_cv": {
            "about": "ଲାଲ ରକ୍ତ କଣିକାର ଆକୃତିରେ କେତେ ପାର୍ଥକ୍ୟ ଅଛି ତାହାର ମାପ।",
            "high": "ଅଧିକ RDW ଅର୍ଥ ଲାଲ କଣିକାର ଆକୃତି ଭିନ୍ନ ଭିନ୍ନ, ଯାହା ଆୟରନ, ବି୧୨ କିମ୍ବା ଫୋଲେଟ ଅଭାବରେ ଶୀଘ୍ର ଦେଖାଯାଏ।",
            "low": "କମ RDW ଅର୍ଥ କଣିକାଗୁଡ଼ିକ ଅଧିକ ସମାନ ଏବଂ ଏହା ସାଧାରଣତଃ ଚିନ୍ତାର ବିଷୟ ନୁହେଁ।",
            "tips": "RDW ବଢ଼ିବା ଓ MCV କମିବା ଏକସଙ୍ଗେ ଆୟରନ ଅଭାବକୁ ସୂଚାଏ।",
        },
        "mpv": {
            "about": "ଆପଣଙ୍କ ପ୍ଲେଟଲେଟର ହାରାହାରି ଆକାର।",
            "high": "ବଡ଼ ପ୍ଲେଟଲେଟ ସେତେବେଳେ ଦେଖାଯାଏ ଯେତେବେଳେ ଶରୀର ଅଧିକ ପ୍ଲେଟଲେଟ ତିଆରି କରୁଥାଏ, ଯେପରି ପ୍ଲେଟଲେଟ କମିବା କିମ୍ବା ପ୍ରଦାହ ପରେ।",
            "low": "ଛୋଟ ପ୍ଲେଟଲେଟ ସେତେବେଳେ ଦେଖାଯାଏ ଯେତେବେଳେ ପ୍ଲେଟଲେଟ ତିଆରି କମିଯାଏ।",
            "tips": "MPV ମୁଖ୍ୟତଃ ପ୍ଲେଟଲେଟ ସଂଖ୍ୟା ସହ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ, ଏକାକୀ ନୁହେଁ।",
        },
    },
}

# Localised about / high / low / tips copy for every marker in the catalogue.
NOTES = {
    "hi": {**EXTRA_NOTES["hi"], **NOTES_HI},
    "or": {**EXTRA_NOTES["or"], **NOTES_OR},
}

# Category headings shown beside every marker row.
CATEGORY_NAMES = {
    "hi": {
        "Complete Blood Count": "पूर्ण रक्त गणना (CBC)",
        "Metabolic": "मेटाबोलिक",
        "Kidney Function": "गुर्दा कार्य",
        "Electrolytes": "इलेक्ट्रोलाइट्स",
        "Lipid Profile": "लिपिड प्रोफाइल",
        "Liver Function": "यकृत कार्य",
        "Thyroid": "थायरॉइड",
        "Vitamins & Minerals": "विटामिन और खनिज",
    },
    "or": {
        "Complete Blood Count": "ସମ୍ପୂର୍ଣ୍ଣ ରକ୍ତ ଗଣନା (CBC)",
        "Metabolic": "ମେଟାବୋଲିକ",
        "Kidney Function": "କିଡନୀ କାର୍ଯ୍ୟ",
        "Electrolytes": "ଇଲେକ୍ଟ୍ରୋଲାଇଟ୍ସ",
        "Lipid Profile": "ଲିପିଡ ପ୍ରୋଫାଇଲ",
        "Liver Function": "ଯକୃତ କାର୍ଯ୍ୟ",
        "Thyroid": "ଥାଇରଏଡ",
        "Vitamins & Minerals": "ଭିଟାମିନ ଓ ଖଣିଜ",
    },
}

SEX_LABELS = {
    "hi": {"male": "पुरुष", "female": "महिला", "other": "अन्य"},
    "or": {"male": "ପୁରୁଷ", "female": "ମହିଳା", "other": "ଅନ୍ୟ"},
}

# Reasons MediLens gives for leaving a line out of the analysis.
AMBIGUOUS_REASONS = {
    "hi": {
        "Named in the report but no numeric value could be read.": "रिपोर्ट में नाम है, पर कोई संख्यात्मक मान नहीं पढ़ा जा सका।",
        "The value looks implausible, so it was left out of the analysis.": "मान अविश्वसनीय लगता है, इसलिए इसे विश्लेषण से बाहर रखा गया।",
    },
    "or": {
        "Named in the report but no numeric value could be read.": "ରିପୋର୍ଟରେ ନାମ ଅଛି, କିନ୍ତୁ କୌଣସି ସଂଖ୍ୟାତ୍ମକ ମୂଲ୍ୟ ପଢ଼ାଯାଇପାରିଲା ନାହିଁ।",
        "The value looks implausible, so it was left out of the analysis.": "ମୂଲ୍ୟ ଅବିଶ୍ୱସନୀୟ ମନେହେଉଛି, ତେଣୁ ଏହାକୁ ବିଶ୍ଳେଷଣରୁ ବାଦ ଦିଆଯାଇଛି।",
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
    "or": "ଏହା ଆପଣଙ୍କ ରିପୋର୍ଟର ବ୍ୟାଖ୍ୟା, ନିଦାନ ନୁହେଁ। ସନ୍ଦର୍ଭ ସୀମା ପ୍ରତ୍ୟେକ ଲାବରେଟୋରୀରେ ଅଲଗା ହୋଇଥାଏ — ଚିନ୍ତା ଥିଲେ ଡାକ୍ତରଙ୍କ ସହ ପରାମର୍ଶ କରନ୍ତୁ।",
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
        "urgent_insight_title": "Values needing urgent attention",
        "urgent_body": "{names} are far outside the reference interval. Please contact a doctor rather than waiting.",
        "above_title": "{name} is above range",
        "below_title": "{name} is below range",
        "marker_insight_body": "{value} {unit} against a reference of {low}–{high} {unit}. {explanation} {tips}",
        "critical_prefix": "This value is far outside the reference interval.",
        "normal_line": "Within the reference interval of {low}–{high} {unit}.",
        "lipid_title": "Lipid pattern",
        "lipid_body": "Several lipid markers are raised together, which is a pattern doctors often treat as a single heart-health picture.",
        "anemia_title": "Possible iron-deficiency pattern",
        "anemia_body": "Low hemoglobin together with low iron markers often points to iron deficiency. Iron studies usually confirm it.",
        "sugar_title": "Blood-sugar follow-up",
        "sugar_body": "A raised sugar marker is best confirmed with a repeat fasting glucose and HbA1c before any conclusion.",
        "nothing_title": "Nothing flagged",
        "nothing_body": "No marker crossed its reference interval. Routine annual screening is still worthwhile.",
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
        "urgent_insight_title": "तुरंत ध्यान देने वाली जाँचें",
        "urgent_body": "{names} संदर्भ सीमा से बहुत दूर हैं। कृपया इंतज़ार करने के बजाय डॉक्टर से संपर्क करें।",
        "above_title": "{name} सीमा से अधिक है",
        "below_title": "{name} सीमा से कम है",
        "marker_insight_body": "{value} {unit}, संदर्भ सीमा {low}–{high} {unit} के मुकाबले। {explanation} {tips}",
        "critical_prefix": "यह मान संदर्भ सीमा से बहुत दूर है।",
        "normal_line": "{low}–{high} {unit} की संदर्भ सीमा के भीतर।",
        "lipid_title": "लिपिड पैटर्न",
        "lipid_body": "कई लिपिड मान एक साथ बढ़े हैं, जिसे डॉक्टर आमतौर पर हृदय स्वास्थ्य की एक ही तस्वीर मानते हैं।",
        "anemia_title": "आयरन की कमी का संभावित पैटर्न",
        "anemia_body": "कम हीमोग्लोबिन के साथ कम आयरन वाले मान अक्सर आयरन की कमी दिखाते हैं। इसकी पुष्टि आयरन स्टडी से होती है।",
        "sugar_title": "शुगर की आगे की जाँच",
        "sugar_body": "बढ़े हुए शुगर मान की पुष्टि किसी निष्कर्ष से पहले दोबारा खाली पेट शुगर और HbA1c से करनी चाहिए।",
        "nothing_title": "कुछ भी चिह्नित नहीं",
        "nothing_body": "कोई भी मान संदर्भ सीमा से बाहर नहीं गया। सालाना नियमित जाँच फिर भी उपयोगी है।",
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
        "urgent_insight_title": "ତୁରନ୍ତ ଧ୍ୟାନ ଆବଶ୍ୟକ କରୁଥିବା ମୂଲ୍ୟ",
        "urgent_body": "{names} ସନ୍ଦର୍ଭ ସୀମାରୁ ବହୁତ ଦୂରରେ ଅଛି। ଅପେକ୍ଷା ନ କରି ଡାକ୍ତରଙ୍କ ସହ ସମ୍ପର୍କ କରନ୍ତୁ।",
        "above_title": "{name} ସୀମାରୁ ଅଧିକ ଅଛି",
        "below_title": "{name} ସୀମାରୁ କମ ଅଛି",
        "marker_insight_body": "{value} {unit}, ସନ୍ଦର୍ଭ ସୀମା {low}–{high} {unit} ତୁଳନାରେ। {explanation} {tips}",
        "critical_prefix": "ଏହି ମୂଲ୍ୟ ସନ୍ଦର୍ଭ ସୀମାରୁ ବହୁତ ଦୂରରେ ଅଛି।",
        "normal_line": "{low}–{high} {unit} ସନ୍ଦର୍ଭ ସୀମା ଭିତରେ।",
        "lipid_title": "ଲିପିଡ ଧାରା",
        "lipid_body": "ଅନେକ ଲିପିଡ ମୂଲ୍ୟ ଏକାଠି ବଢ଼ିଛି, ଯାହାକୁ ଡାକ୍ତର ସାଧାରଣତଃ ଗୋଟିଏ ହୃଦୟ ସ୍ୱାସ୍ଥ୍ୟ ଚିତ୍ର ଭାବରେ ଦେଖନ୍ତି।",
        "anemia_title": "ଲୌହ ଅଭାବର ସମ୍ଭାବ୍ୟ ଧାରା",
        "anemia_body": "କମ ହିମୋଗ୍ଲୋବିନ ସହ କମ ଲୌହ ମୂଲ୍ୟ ପ୍ରାୟତଃ ଲୌହ ଅଭାବ ସୂଚାଏ। ଲୌହ ଅଧ୍ୟୟନ ଏହାକୁ ନିଶ୍ଚିତ କରେ।",
        "sugar_title": "ଶର୍କରା ପାଇଁ ପରବର୍ତ୍ତୀ ପରୀକ୍ଷା",
        "sugar_body": "ବଢ଼ିଥିବା ଶର୍କରା ମୂଲ୍ୟକୁ କୌଣସି ସିଦ୍ଧାନ୍ତ ପୂର୍ବରୁ ପୁନଃ ଉପବାସ ଶର୍କରା ଓ HbA1c ଦ୍ୱାରା ନିଶ୍ଚିତ କରିବା ଉଚିତ।",
        "nothing_title": "କିଛି ଚିହ୍ନଟ ହୋଇନାହିଁ",
        "nothing_body": "କୌଣସି ମୂଲ୍ୟ ସନ୍ଦର୍ଭ ସୀମା ବାହାରକୁ ଯାଇନାହିଁ। ବାର୍ଷିକ ନିୟମିତ ପରୀକ୍ଷା ତଥାପି ଉପଯୋଗୀ।",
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


def local_category(name, lang):
    lang = normalise(lang)
    if lang == "en":
        return name
    return CATEGORY_NAMES.get(lang, {}).get(name, name)


def local_sex(sex, lang):
    lang = normalise(lang)
    if not sex or lang == "en":
        return sex
    return SEX_LABELS.get(lang, {}).get(str(sex).lower(), sex)


def local_reason(reason, lang):
    lang = normalise(lang)
    if not reason or lang == "en":
        return reason
    return AMBIGUOUS_REASONS.get(lang, {}).get(reason, reason)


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


def _fmt(num):
    if num is None:
        return "–"
    value = float(num)
    if value == int(value):
        return str(int(value))
    return f"{value:g}"


def local_note(test_key, field, fallback, lang):
    """Translated catalogue copy (about / high / low / tips) for one marker."""
    lang = normalise(lang)
    if lang == "en":
        return fallback
    entry = NOTES.get(lang, {}).get(test_key) or {}
    return entry.get(field) or fallback


def _local_explanation(row, lang):
    """The plain-language sentence shown when a marker row is opened."""
    fallback = row.get("explanation", "")
    if row.get("status") == "normal":
        return phrase(
            lang,
            "normal_line",
            low=_fmt(row.get("low")),
            high=_fmt(row.get("high")),
            unit=row.get("unit", ""),
        )
    note = NOTES.get(lang, {}).get(row.get("test_key")) or {}
    if row.get("status") == "critical":
        side = "high" if (row.get("value") or 0) > (row.get("high") or 0) else "low"
        translated = note.get(side)
        if not translated:
            return fallback
        return phrase(lang, "critical_prefix") + " " + translated
    field = "high" if row.get("status") == "high" else "low"
    return note.get(field) or fallback


def localised_insights(results, lang):
    """Rebuild the insight cards from report rows in the chosen language."""
    abnormal = [r for r in results if r.get("status") in {"high", "low", "critical"}]
    critical = [r for r in results if r.get("status") == "critical"]
    insights = []

    if critical:
        names = ", ".join(
            f"{r['name']} ({_fmt(r['value'])} {r['unit']})" for r in critical
        )
        insights.append(
            {
                "level": "critical",
                "title": phrase(lang, "urgent_insight_title"),
                "body": phrase(lang, "urgent_body", names=names),
            }
        )

    for row in [r for r in abnormal if r.get("status") != "critical"][:6]:
        insights.append(
            {
                "level": "warning",
                "title": phrase(
                    lang,
                    "above_title" if row["status"] == "high" else "below_title",
                    name=row["name"],
                ),
                "body": phrase(
                    lang,
                    "marker_insight_body",
                    value=_fmt(row["value"]),
                    unit=row["unit"],
                    low=_fmt(row["low"]),
                    high=_fmt(row["high"]),
                    explanation=row.get("explanation", ""),
                    tips=row.get("tips", ""),
                ).strip(),
            }
        )

    lipid_flags = [
        r for r in results if r.get("category") == "Lipid Profile" and r.get("status") == "high"
    ]
    if len(lipid_flags) >= 2:
        insights.append(
            {"level": "info", "title": phrase(lang, "lipid_title"), "body": phrase(lang, "lipid_body")}
        )

    anemia_flags = [
        r for r in results
        if r.get("test_key") in {"hemoglobin", "mcv", "ferritin", "iron"} and r.get("status") == "low"
    ]
    if len(anemia_flags) >= 2:
        insights.append(
            {"level": "info", "title": phrase(lang, "anemia_title"), "body": phrase(lang, "anemia_body")}
        )

    sugar_flags = [
        r for r in results if r.get("test_key") in {"hba1c", "glucose_fasting"} and r.get("status") == "high"
    ]
    if sugar_flags:
        insights.append(
            {"level": "info", "title": phrase(lang, "sugar_title"), "body": phrase(lang, "sugar_body")}
        )

    if not abnormal:
        insights.append(
            {"level": "good", "title": phrase(lang, "nothing_title"), "body": phrase(lang, "nothing_body")}
        )

    return insights


def localise_report(report, lang):
    """Return a copy of a report payload with everything read out in `lang`."""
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
            "category": local_category(row.get("category"), lang),
            "status_label": status_label(row["status"], lang),
            "about": local_note(row["test_key"], "about", row.get("about"), lang),
            "tips": local_note(row["test_key"], "tips", row.get("tips"), lang),
            "explanation": _local_explanation(row, lang),
        }
        for row in report.get("results", [])
    ]
    localised["insights"] = localised_insights(localised["results"], lang)
    localised["missing"] = [
        {
            **item,
            "name": local_name(item.get("test_key"), item.get("name", ""), lang),
            "category": local_category(item.get("category"), lang),
        }
        for item in report.get("missing") or []
    ]
    localised["ambiguous"] = [
        {
            **item,
            "name": local_name(item.get("test_key"), item.get("name", ""), lang),
            "reason": local_reason(item.get("reason"), lang),
        }
        for item in report.get("ambiguous") or []
    ]
    if report.get("patient"):
        localised["patient"] = {
            **report["patient"],
            "sex": local_sex(report["patient"].get("sex"), lang),
        }
    localised["status_labels"] = STATUS_LABELS[lang]
    return localised
