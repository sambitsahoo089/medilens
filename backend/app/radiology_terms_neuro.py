"""Glossary of brain, head and spine wording used in typed CT/MRI reports."""

TERMS = {
    "no_evidence": {
        "pattern": r"no\s+evidence\s+of|no\s+obvious\s+|negative\s+for",
        "en": ("No evidence of", "The radiologist looked for this and did not find it in the scan."),
        "hi": (
            "इसके संकेत नहीं",
            "रेडियोलॉजिस्ट ने इसे देखा और स्कैन में यह नहीं मिला।",
        ),
        "or": (
            "ଏହାର ଲକ୍ଷଣ ନାହିଁ",
            "ରେଡିଓଲୋଜିଷ୍ଟ ଏହା ଖୋଜିଥିଲେ ଏବଂ ସ୍କାନରେ ଏହା ମିଳିଲା ନାହିଁ।",
        ),
    },
    "no_abnormality": {
        "pattern": r"no\s+(?:acute|significant|obvious|gross)?\s*(?:intracranial|intra-cranial)?\s*abnormalit|no\s+acute\s+(?:finding|change|event)|within\s+normal\s+limits",
        "en": (
            "No acute abnormality",
            "The radiologist did not see anything in this scan that needs urgent treatment.",
        ),
        "hi": (
            "कोई ताज़ा असामान्यता नहीं",
            "रेडियोलॉजिस्ट को इस स्कैन में ऐसा कुछ नहीं दिखा जिसके लिए तुरंत इलाज ज़रूरी हो।",
        ),
        "or": (
            "କୌଣସି ନୂଆ ଅସ୍ୱାଭାବିକତା ନାହିଁ",
            "ରେଡିଓଲୋଜିଷ୍ଟ ଏହି ସ୍କାନରେ ତୁରନ୍ତ ଚିକିତ୍ସା ଆବଶ୍ୟକ କରୁଥିବା କୌଣସି କିଛି ଦେଖିନାହାନ୍ତି।",
        ),
    },
    "normal_study": {
        "pattern": r"unremarkable|normal\s+(?:study|scan|examination|appearing)|essentially\s+normal",
        "en": (
            "Unremarkable / normal",
            "Nothing in this scan was considered abnormal by the radiologist.",
        ),
        "hi": (
            "सामान्य / उल्लेखनीय कुछ नहीं",
            "इस स्कैन में रेडियोलॉजिस्ट को कुछ भी असामान्य नहीं लगा।",
        ),
        "or": (
            "ସ୍ୱାଭାବିକ / ଉଲ୍ଲେଖନୀୟ କିଛି ନାହିଁ",
            "ଏହି ସ୍କାନରେ ରେଡିଓଲୋଜିଷ୍ଟଙ୍କୁ କିଛି ଅସ୍ୱାଭାବିକ ଲାଗିଲା ନାହିଁ।",
        ),
    },
    "bleed": {
        "pattern": r"haemorrhag|hemorrhag|\bbleed\b|\bhaematoma\b|\bhematoma\b|subdural|subarachnoid|\bepidural\b|intraventricular",
        "en": (
            "Haemorrhage (bleed)",
            "Blood outside the normal blood vessels. This is a serious finding that a doctor needs to see.",
        ),
        "hi": (
            "हैमरेज (खून बहना)",
            "सामान्य रक्त वाहिकाओं के बाहर खून। यह गंभीर निष्कर्ष है और डॉक्टर को दिखाना चाहिए।",
        ),
        "or": (
            "ହେମରେଜ (ରକ୍ତସ୍ରାବ)",
            "ସାଧାରଣ ରକ୍ତନାଳୀ ବାହାରେ ରକ୍ତ। ଏହା ଏକ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ ଫଳାଫଳ, ଡାକ୍ତରଙ୍କୁ ଦେଖାନ୍ତୁ।",
        ),
    },
    "infarct": {
        "pattern": r"infarct|ischaem|ischem",
        "en": (
            "Infarct (reduced blood supply)",
            "An area of tissue that has lost some of its blood supply. Doctors read this together with your symptoms and examination.",
        ),
        "hi": (
            "इन्फार्क्ट (रक्त आपूर्ति में कमी)",
            "ऊतक का वह हिस्सा जिसकी रक्त आपूर्ति कुछ कम हो गई है। डॉक्टर इसे आपके लक्षणों और जाँच के साथ मिलाकर पढ़ते हैं।",
        ),
        "or": (
            "ଇନଫାର୍କ୍ଟ (ରକ୍ତ ପ୍ରବାହ କମିବା)",
            "ରକ୍ତ ପ୍ରବାହ କିଛି କମିଯାଇଥିବା ତନ୍ତୁର ଅଂଶ। ଡାକ୍ତର ଏହାକୁ ଆପଣଙ୍କ ଲକ୍ଷଣ ଓ ପରୀକ୍ଷା ସହ ମିଶାଇ ପଢ଼ନ୍ତି।",
        ),
    },
    "mass": {
        "pattern": r"\bmass\b|\blesion\b|space[- ]occupying|\bsol\b",
        "en": (
            "Mass or lesion",
            "An abnormal lump or area. A scan alone cannot say what it is; the doctor decides whether more tests are needed.",
        ),
        "hi": (
            "मास या लेज़न (असामान्य गाँठ)",
            "एक असामान्य गाँठ या हिस्सा। सिर्फ स्कैन से यह नहीं कहा जा सकता कि यह क्या है; आगे की जाँच डॉक्टर तय करते हैं।",
        ),
        "or": (
            "ମାସ କିମ୍ବା ଲିଜନ (ଅସ୍ୱାଭାବିକ ଗଣ୍ଠି)",
            "ଏକ ଅସ୍ୱାଭାବିକ ଗଣ୍ଠି କିମ୍ବା ଅଂଶ। କେବଳ ସ୍କାନରୁ ଏହା କଣ ଜଣାଯାଏ ନାହିଁ; ଆଗକୁ କେଉଁ ପରୀକ୍ଷା ଦରକାର ତାହା ଡାକ୍ତର ନିର୍ଣ୍ଣୟ କରନ୍ତି।",
        ),
    },
    "shift": {
        "pattern": r"midline\s+shift|\bherniation\b|mass\s+effect",
        "en": (
            "Midline shift / herniation",
            "The brain's structures are pushed to one side. This needs urgent medical attention.",
        ),
        "hi": (
            "मिडलाइन शिफ्ट / हर्निएशन",
            "मस्तिष्क की संरचनाएँ एक तरफ धकेल दी गई हैं। इसमें तुरंत डॉक्टर से मिलना ज़रूरी है।",
        ),
        "or": (
            "ମିଡଲାଇନ ସିଫ୍ଟ / ହାର୍ନିଏସନ",
            "ମସ୍ତିଷ୍କର ଗଠନଗୁଡ଼ିକ ଏକ ପାଖକୁ ଠେଲାଯାଇଛି। ଏଥିରେ ତୁରନ୍ତ ଡାକ୍ତରଙ୍କ ସହ ପରାମର୍ଶ ଦରକାର।",
        ),
    },
    "hydrocephalus": {
        "pattern": r"hydrocephalus|ventriculomegaly|dilated\s+ventricles",
        "en": (
            "Hydrocephalus",
            "More fluid than usual in the spaces inside the brain.",
        ),
        "hi": ("हाइड्रोसिफ़लस", "मस्तिष्क के अंदर के खाली हिस्सों में सामान्य से अधिक तरल।"),
        "or": ("ହାଇଡ୍ରୋସେଫାଲସ", "ମସ୍ତିଷ୍କ ଭିତରର ଖାଲି ଅଂଶରେ ସାଧାରଣଠାରୁ ଅଧିକ ତରଳ।"),
    },
    "hypodensity": {
        "pattern": r"hypodensit|hypodense|hypoattenuat|low\s+attenuation",
        "en": (
            "Hypodensity (darker patch)",
            "A patch that looks darker than the tissue around it. It can be swelling, an old scar, or an area with less blood flow.",
        ),
        "hi": (
            "हाइपोडेंसिटी (गहरा धब्बा)",
            "आस-पास के ऊतक से अधिक गहरा दिखने वाला हिस्सा। यह सूजन, पुराना निशान या कम रक्त आपूर्ति वाला क्षेत्र हो सकता है।",
        ),
        "or": (
            "ହାଇପୋଡେନସିଟି (ଗାଢ଼ ଦାଗ)",
            "ଆଖପାଖ ତନ୍ତୁଠାରୁ ଅଧିକ ଗାଢ଼ ଦେଖାଯାଉଥିବା ଅଂଶ। ଏହା ଫୁଲା, ପୁରୁଣା ଦାଗ କିମ୍ବା କମ ରକ୍ତ ପ୍ରବାହ ଥିବା ଅଞ୍ଚଳ ହୋଇପାରେ।",
        ),
    },
    "hyperdensity": {
        "pattern": r"hyperdensit|hyperdense|hyperattenuat|high\s+attenuation",
        "en": (
            "Hyperdensity (brighter patch)",
            "A patch that looks brighter. On a plain CT this is often blood, bone or calcium.",
        ),
        "hi": (
            "हाइपरडेंसिटी (चमकीला धब्बा)",
            "अधिक चमकीला दिखने वाला हिस्सा। सादे CT में यह अक्सर खून, हड्डी या कैल्शियम होता है।",
        ),
        "or": (
            "ହାଇପରଡେନସିଟି (ଉଜ୍ଜ୍ୱଳ ଦାଗ)",
            "ଅଧିକ ଉଜ୍ଜ୍ୱଳ ଦେଖାଯାଉଥିବା ଅଂଶ। ସାଧାରଣ CTରେ ଏହା ପ୍ରାୟତଃ ରକ୍ତ, ହାଡ଼ କିମ୍ବା କ୍ୟାଲସିଅମ ହୋଇଥାଏ।",
        ),
    },
    "swelling": {
        "pattern": r"oedema|edema|\bswelling\b",
        "en": (
            "Oedema (swelling)",
            "Extra fluid in the tissue, which can follow injury, infection or reduced blood flow.",
        ),
        "hi": (
            "शोफ (सूजन)",
            "ऊतक में अतिरिक्त तरल, जो चोट, संक्रमण या कम रक्त आपूर्ति के बाद हो सकता है।",
        ),
        "or": (
            "ଶୋଫ (ଫୁଲା)",
            "ତନ୍ତୁରେ ଅତିରିକ୍ତ ତରଳ, ଯାହା ଆଘାତ, ସଂକ୍ରମଣ କିମ୍ବା କମ ରକ୍ତ ପ୍ରବାହ ପରେ ହୋଇପାରେ।",
        ),
    },
    "atrophy": {
        "pattern": r"\batroph",
        "en": (
            "Atrophy",
            "The brain or an organ looks smaller than expected for this age. It is common with ageing.",
        ),
        "hi": (
            "एट्रॉफी (सिकुड़न)",
            "मस्तिष्क या अंग इस उम्र के हिसाब से छोटा दिखता है। उम्र बढ़ने के साथ यह आम है।",
        ),
        "or": (
            "ଆଟ୍ରୋଫି (ସଙ୍କୁଚିତ)",
            "ମସ୍ତିଷ୍କ କିମ୍ବା ଅଙ୍ଗ ଏହି ବୟସ ଅନୁସାରେ ଛୋଟ ଦେଖାଯାଏ। ବୟସ ବଢ଼ିବା ସହ ଏହା ସାଧାରଣ।",
        ),
    },
    "small_vessel": {
        "pattern": r"white\s+matter|small\s+vessel|periventricular|leukoaraiosis|chronic\s+ischaem|chronic\s+ischem",
        "en": (
            "Small-vessel / white-matter changes",
            "Tiny age-related changes in the brain's small blood vessels. They are very common and often unrelated to today's symptoms.",
        ),
        "hi": (
            "छोटी रक्त वाहिकाओं के बदलाव",
            "मस्तिष्क की छोटी रक्त वाहिकाओं में उम्र के साथ होने वाले बहुत छोटे बदलाव। ये बहुत आम हैं और अक्सर आज के लक्षणों से जुड़े नहीं होते।",
        ),
        "or": (
            "ଛୋଟ ରକ୍ତନାଳୀ ପରିବର୍ତ୍ତନ",
            "ମସ୍ତିଷ୍କର ଛୋଟ ରକ୍ତନାଳୀରେ ବୟସ ସହ ହେଉଥିବା ଅତି ଛୋଟ ପରିବର୍ତ୍ତନ। ଏହା ବହୁତ ସାଧାରଣ ଓ ପ୍ରାୟତଃ ଆଜିର ଲକ୍ଷଣ ସହ ଜଡ଼ିତ ନୁହେଁ।",
        ),
    },
    "sinus": {
        "pattern": r"sinusitis|mucosal\s+thickening|mucosal\s+disease|opacification\s+of\s+the\s+(?:maxillary|ethmoid|frontal|sphenoid)",
        "en": (
            "Sinusitis / mucosal thickening",
            "Swelling of the lining inside the air spaces of the face, often from a cold or allergy.",
        ),
        "hi": (
            "साइनसाइटिस / म्यूकोसल थिकनिंग",
            "चेहरे के हवा भरे हिस्सों की अंदरूनी परत में सूजन, अक्सर सर्दी या एलर्जी से।",
        ),
        "or": (
            "ସାଇନସାଇଟିସ / ମ୍ୟୁକୋସାଲ ମୋଟା",
            "ମୁହଁର ବାୟୁ ପୂର୍ଣ୍ଣ ଅଂଶର ଭିତର ଆସ୍ତରରେ ଫୁଲା, ପ୍ରାୟତଃ ଥଣ୍ଡା କିମ୍ବା ଆଲର୍ଜିରୁ।",
        ),
    },
    "mastoid": {
        "pattern": r"mastoid",
        "en": (
            "Mastoid changes",
            "Fluid or thickening in the small air cells behind the ear, often with an ear infection.",
        ),
        "hi": (
            "मास्टॉइड बदलाव",
            "कान के पीछे की छोटी हवा-कोशिकाओं में तरल या मोटाई, अक्सर कान के संक्रमण के साथ।",
        ),
        "or": (
            "ମାଷ୍ଟଏଡ ପରିବର୍ତ୍ତନ",
            "କାନ ପଛରେ ଥିବା ଛୋଟ ବାୟୁ କୋଷରେ ତରଳ କିମ୍ବା ମୋଟା, ପ୍ରାୟତଃ କାନ ସଂକ୍ରମଣ ସହ।",
        ),
    },
    "fracture": {
        "pattern": r"fractur",
        "en": ("Fracture", "A crack or break in a bone."),
        "hi": ("फ्रैक्चर (हड्डी टूटना)", "हड्डी में दरार या टूटन।"),
        "or": ("ଫ୍ରାକଚର (ହାଡ଼ ଭାଙ୍ଗିବା)", "ହାଡ଼ରେ ଫାଟ କିମ୍ବା ଭାଙ୍ଗିବା।"),
    },
    "spine": {
        "pattern": r"disc\s+bulge|disc\s+herniation|disc\s+protrusion|degenerative|spondylosis|osteophyt|annular\s+tear|ligamentum\s+flavum",
        "en": (
            "Disc bulge / degenerative changes",
            "Age-related wear of the spine: a disc pushes slightly out, or the bone edges thicken. Very common and often not the cause of pain.",
        ),
        "hi": (
            "डिस्क बल्ज / डिजनरेटिव बदलाव",
            "रीढ़ की उम्र से जुड़ी घिसावट: डिस्क थोड़ी बाहर निकलती है या हड्डी के किनारे मोटे होते हैं। यह बहुत आम है और अक्सर दर्द का कारण नहीं होता।",
        ),
        "or": (
            "ଡିସ୍କ ବଲ୍ଜ / ଡିଜେନେରେଟିଭ ପରିବର୍ତ୍ତନ",
            "ମେରୁଦଣ୍ଡର ବୟସ ସମ୍ବନ୍ଧୀୟ କ୍ଷୟ: ଡିସ୍କ ସାମାନ୍ୟ ବାହାରକୁ ଆସେ କିମ୍ବା ହାଡ଼ର ଧାର ମୋଟା ହୁଏ। ଏହା ବହୁତ ସାଧାରଣ ଓ ପ୍ରାୟତଃ ଯନ୍ତ୍ରଣାର କାରଣ ନୁହେଁ।",
        ),
    },
}
