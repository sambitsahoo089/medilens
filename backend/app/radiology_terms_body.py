"""Glossary of chest, abdomen, pelvis and general wording used in typed CT/MRI reports."""

TERMS = {
    "consolidation": {
        "pattern": r"consolidation|opacit|infiltrat",
        "en": (
            "Consolidation / opacity",
            "An area of the lung that looks filled with fluid or inflammation instead of air.",
        ),
        "hi": (
            "कंसॉलिडेशन / ओपेसिटी",
            "फेफड़े का वह हिस्सा जो हवा की जगह तरल या सूजन से भरा दिखता है।",
        ),
        "or": (
            "କନସୋଲିଡେସନ / ଓପାସିଟି",
            "ଫେଫଡ଼ାର ଯେଉଁ ଅଂଶ ବାୟୁ ବଦଳରେ ତରଳ କିମ୍ବା ପ୍ରଦାହରେ ଭରା ଦେଖାଯାଏ।",
        ),
    },
    "effusion": {
        "pattern": r"effusion|pleural\s+fluid",
        "en": ("Pleural effusion", "Fluid in the space around the lung."),
        "hi": ("प्लूरल एफ्यूजन", "फेफड़े के आसपास की जगह में तरल।"),
        "or": ("ପ୍ଲୁରାଲ ଇଫ୍ୟୁଜନ", "ଫେଫଡ଼ା ଚାରିପାଖ ଜାଗାରେ ତରଳ।"),
    },
    "nodule": {
        "pattern": r"\bnodule\b|\bnodular\b",
        "en": (
            "Nodule",
            "A small rounded spot. Most small nodules are harmless, but doctors compare them over time.",
        ),
        "hi": (
            "नोड्यूल (छोटी गाँठ)",
            "एक छोटा गोल धब्बा। ज़्यादातर छोटे नोड्यूल हानिरहित होते हैं, पर डॉक्टर समय के साथ इनकी तुलना करते हैं।",
        ),
        "or": (
            "ନୋଡ୍ୟୁଲ (ଛୋଟ ଗଣ୍ଠି)",
            "ଏକ ଛୋଟ ଗୋଲାକାର ଦାଗ। ଅଧିକାଂଶ ଛୋଟ ନୋଡ୍ୟୁଲ ନିରାପଦ, କିନ୍ତୁ ଡାକ୍ତର ସମୟ ସହ ତୁଳନା କରନ୍ତି।",
        ),
    },
    "nodes": {
        "pattern": r"lymph\s+node|lymphadenopath",
        "en": (
            "Lymph nodes",
            "Small immune glands that swell with infection or inflammation. The report says whether their size looks normal.",
        ),
        "hi": (
            "लिम्फ नोड्स",
            "छोटी प्रतिरक्षा ग्रंथियाँ जो संक्रमण या सूजन में बढ़ जाती हैं। रिपोर्ट बताती है कि आकार सामान्य लगता है या नहीं।",
        ),
        "or": (
            "ଲିମ୍ଫ ନୋଡସ",
            "ସଂକ୍ରମଣ କିମ୍ବା ପ୍ରଦାହରେ ବଢ଼ିଯାଉଥିବା ଛୋଟ ପ୍ରତିରୋଧକ ଗ୍ରନ୍ଥି। ଆକାର ସ୍ୱାଭାବିକ ଲାଗୁଛି କି ନାହିଁ ରିପୋର୍ଟ କହେ।",
        ),
    },
    "calcification": {
        "pattern": r"calcification|calcified|calcific",
        "en": ("Calcification", "A small hard spot of calcium, usually old and harmless."),
        "hi": ("कैल्सिफिकेशन", "कैल्शियम का एक छोटा सख्त धब्बा, आमतौर पर पुराना और हानिरहित।"),
        "or": ("କ୍ୟାଲସିଫିକେସନ", "କ୍ୟାଲସିଅମର ଏକ ଛୋଟ କଠିନ ଦାଗ, ପ୍ରାୟତଃ ପୁରୁଣା ଓ ନିରାପଦ।"),
    },
    "cyst": {
        "pattern": r"\bcyst\b|\bcystic\b",
        "en": ("Cyst", "A fluid-filled sac, usually harmless."),
        "hi": ("सिस्ट (তরল थैली)", "तरल से भरी थैली, आमतौर पर हानिरहित।"),
        "or": ("ସିଷ୍ଟ (ତରଳ ଥଳି)", "ତରଳରେ ଭରା ଥଳି, ପ୍ରାୟତଃ ନିରାପଦ।"),
    },
    "gallstone": {
        "pattern": r"gall\s?stone|cholelithiasis|gallbladder\s+calcul",
        "en": (
            "Gallstone",
            "A hard stone in the gallbladder. It matters mainly if it causes pain or blocks the bile duct.",
        ),
        "hi": (
            "पित्ताशय की पथरी",
            "पित्ताशय में सख्त पथरी। यह मुख्यतः तब मायने रखती है जब दर्द दे या पित्त नली रोके।",
        ),
        "or": (
            "ପିତ୍ତାଶୟ ପଥର",
            "ପିତ୍ତାଶୟରେ କଠିନ ପଥର। ଏହା ମୁଖ୍ୟତଃ ଯନ୍ତ୍ରଣା ଦେଲେ କିମ୍ବା ପିତ୍ତ ନଳୀ ଅଟକାଇଲେ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ।",
        ),
    },
    "fatty_liver": {
        "pattern": r"fatty\s+liver|hepatic\s+steatosis|steatosis",
        "en": (
            "Fatty liver",
            "Fat stored in the liver, common with weight gain, sugary food and alcohol.",
        ),
        "hi": ("फैटी लिवर", "यकृत में जमा चर्बी, जो वजन बढ़ने, मीठे खाने और शराब के साथ आम है।"),
        "or": ("ଫ୍ୟାଟି ଲିଭର", "ଯକୃତରେ ଜମା ଚର୍ବି, ଓଜନ ବଢ଼ିବା, ମିଠା ଖାଦ୍ୟ ଓ ମଦ ସହ ସାଧାରଣ।"),
    },
    "stone": {
        "pattern": r"calculus|calculi|\bstone\b|renal\s+colic",
        "en": (
            "Stone / calculus",
            "A hard stone in the kidney or urinary tract. It matters when it blocks urine or causes pain.",
        ),
        "hi": (
            "पथरी",
            "गुर्दे या मूत्र मार्ग में सख्त पथरी। यह तब मायने रखती है जब पेशाब रोके या दर्द दे।",
        ),
        "or": (
            "ପଥର",
            "କିଡନୀ କିମ୍ବା ମୂତ୍ରନଳୀରେ କଠିନ ପଥର। ଏହା ମୂତ୍ର ଅଟକାଇଲେ କିମ୍ବା ଯନ୍ତ୍ରଣା ଦେଲେ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ।",
        ),
    },
    "hydronephrosis": {
        "pattern": r"hydronephros|hydroureter",
        "en": (
            "Hydronephrosis",
            "The kidney is swollen because urine drains slowly, often because of a stone.",
        ),
        "hi": (
            "हाइड्रोनेफ्रोसिस",
            "गुर्दा सूजा हुआ है क्योंकि पेशाब धीरे निकलता है, अक्सर पथरी के कारण।",
        ),
        "or": (
            "ହାଇଡ୍ରୋନେଫ୍ରୋସିସ",
            "ମୂତ୍ର ଧୀରେ ବାହାରୁଥିବାରୁ କିଡନୀ ଫୁଲିଛି, ପ୍ରାୟତଃ ପଥର ଯୋଗୁଁ।",
        ),
    },
    "vessel_calcification": {
        "pattern": r"atherosclerotic|atheroma|vascular\s+calcification|calcific\s+plaque",
        "en": (
            "Atherosclerotic calcification",
            "Calcium in the wall of an artery, a sign of long-standing cholesterol build-up.",
        ),
        "hi": (
            "धमनी की कैल्सिफिकेशन",
            "धमनी की दीवार में कैल्शियम, जो लंबे समय के कोलेस्ट्रॉल जमाव का संकेत है।",
        ),
        "or": (
            "ଧମନୀ କ୍ୟାଲସିଫିକେସନ",
            "ଧମନୀ କାନ୍ଥରେ କ୍ୟାଲସିଅମ, ଦୀର୍ଘକାଳୀନ କୋଲେଷ୍ଟ୍ରଲ ଜମାର ସଙ୍କେତ।",
        ),
    },
    "artefact": {
        "pattern": r"artefact|artifact|motion\s+degrad",
        "en": (
            "Artefact",
            "A mark caused by movement or by the scanner itself, not by your body.",
        ),
        "hi": ("आर्टिफैक्ट", "हिलने या स्कैनर की वजह से बना निशान, आपके शरीर की वजह से नहीं।"),
        "or": ("ଆର୍ଟିଫାକ୍ଟ", "ହଲିବା କିମ୍ବା ସ୍କାନର ଯୋଗୁଁ ହୋଇଥିବା ଦାଗ, ଆପଣଙ୍କ ଶରୀର ଯୋଗୁଁ ନୁହେଁ।"),
    },
    "correlate": {
        "pattern": r"correlate\s+clinically|clinical\s+correlation|clinico-?radiological",
        "en": (
            "Correlate clinically",
            "The radiologist means the scan must be read together with your symptoms and examination.",
        ),
        "hi": (
            "क्लिनिकल कोरिलेशन",
            "रेडियोलॉजिस्ट का अर्थ है कि स्कैन को आपके लक्षण और जाँच के साथ मिलाकर पढ़ना चाहिए।",
        ),
        "or": (
            "କ୍ଲିନିକାଲ କୋରିଲେସନ",
            "ରେଡିଓଲୋଜିଷ୍ଟଙ୍କ ଅର୍ଥ ସ୍କାନକୁ ଆପଣଙ୍କ ଲକ୍ଷଣ ଓ ପରୀକ୍ଷା ସହ ମିଶାଇ ପଢ଼ିବା ଦରକାର।",
        ),
    },
    "followup": {
        "pattern": r"follow[- ]?up|repeat\s+(?:scan|study|imaging)",
        "en": (
            "Follow-up / repeat scan",
            "The radiologist suggests checking the area again later. Ask your doctor when.",
        ),
        "hi": (
            "फॉलो-अप / दोबारा स्कैन",
            "रेडियोलॉजिस्ट कुछ समय बाद उस हिस्से को फिर देखने की सलाह देते हैं। डॉक्टर से समय पूछें।",
        ),
        "or": (
            "ଫଲୋ-ଅପ / ପୁନଃ ସ୍କାନ",
            "ରେଡିଓଲୋଜିଷ୍ଟ କିଛି ସମୟ ପରେ ସେହି ଅଂଶ ପୁଣି ଦେଖିବାକୁ ପରାମର୍ଶ ଦିଅନ୍ତି। କେବେ ତାହା ଡାକ୍ତରଙ୍କୁ ପଚାରନ୍ତୁ।",
        ),
    },
    "contrast": {
        "pattern": r"contrast",
        "en": (
            "Contrast",
            "A dye given before the scan so certain tissues show up more clearly.",
        ),
        "hi": ("कंट्रास्ट", "स्कैन से पहले दिया गया रंग/डाई, जिससे कुछ ऊतक साफ़ दिखें।"),
        "or": ("କଣ୍ଟ୍ରାସ୍ଟ", "ସ୍କାନ ପୂର୍ବରୁ ଦିଆଯାଉଥିବା ରଙ୍ଗ, ଯାହାଦ୍ୱାରା କିଛି ତନ୍ତୁ ସ୍ପଷ୍ଟ ଦେଖାଯାଏ।"),
    },
    "free_fluid": {
        "pattern": r"free\s+fluid|\bascites\b",
        "en": (
            "Free fluid",
            "Fluid where it is not usually seen. How much it matters depends on the amount and the place.",
        ),
        "hi": (
            "फ्री फ्लूइड (मुक्त तरल)",
            "ऐसी जगह तरल जहाँ आमतौर पर नहीं होता। इसका महत्व मात्रा और जगह पर निर्भर करता है।",
        ),
        "or": (
            "ଫ୍ରି ଫ୍ଲୁଇଡ (ମୁକ୍ତ ତରଳ)",
            "ସାଧାରଣତଃ ନ ଥିବା ଜାଗାରେ ତରଳ। ଏହାର ଗୁରୁତ୍ୱ ପରିମାଣ ଓ ସ୍ଥାନ ଉପରେ ନିର୍ଭର କରେ।",
        ),
    },
    "hernia": {
        "pattern": r"\bhernia\b",
        "en": (
            "Hernia",
            "Part of the bowel or tissue pushing through a weak spot in the muscle wall.",
        ),
        "hi": ("हर्निया", "आंत या ऊतक का कोई हिस्सा मांसपेशी की कमज़ोर जगह से बाहर निकलना।"),
        "or": ("ହାର୍ନିଆ", "ଅନ୍ତ କିମ୍ବା ତନ୍ତୁର କିଛି ଅଂଶ ମାଂସପେଶୀର ଦୁର୍ବଳ ଜାଗାରୁ ବାହାରକୁ ଆସିବା।"),
    },
}
