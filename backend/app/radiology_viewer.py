"""Wording for the scan picture viewer and the second-opinion links.

Kept apart from radiology.py so the report explanation and the on-screen
controls can change without touching each other. The viewer only displays the
picture — nothing here reads it, and nothing here diagnoses.
"""

from .i18n import normalise

LABELS = {
    "en": {
        "viewer_title": "The scan picture",
        "viewer_note": "This is your scan, shown so you can look at it with your doctor. "
        "MediLens does not read the picture and cannot say what it shows.",
        "viewer_hint": "Drag to move · use the controls below to zoom and adjust",
        "viewer_zoom": "Zoom",
        "viewer_brightness": "Brightness",
        "viewer_contrast": "Contrast",
        "viewer_rotate": "Rotate",
        "viewer_reset": "Reset",
        "viewer_full": "Open full size",
        "viewer_close": "Close",
        "opinion_title": "Get a radiologist's second opinion",
        "opinion_body": "A second opinion means another radiologist reads the same scan pictures and "
        "writes their own report. That is the honest way to have the pictures looked at — MediLens "
        "cannot do it. These services in India read CT/MRI scans sent online. MediLens is not "
        "connected to any of them, so check their current price and time on their website.",
        "opinion_note": "You can also ask the doctor who ordered the scan for a referral, or ask at "
        "your hospital's radiology department.",
    },
    "hi": {
        "viewer_title": "स्कैन की तस्वीर",
        "viewer_note": "यह आपका स्कैन है, जो इसलिए दिखाया गया है कि आप इसे अपने डॉक्टर के साथ देख "
        "सकें। मेडीलेंस तस्वीर नहीं पढ़ता और यह नहीं बता सकता कि इसमें क्या दिख रहा है।",
        "viewer_hint": "हिलाने के लिए खींचें · ज़ूम और सेटिंग के लिए नीचे दिए कंट्रोल",
        "viewer_zoom": "ज़ूम",
        "viewer_brightness": "चमक",
        "viewer_contrast": "कंट्रास्ट",
        "viewer_rotate": "घुमाएँ",
        "viewer_reset": "रीसेट",
        "viewer_full": "पूरे आकार में खोलें",
        "viewer_close": "बंद करें",
        "opinion_title": "किसी रेडियोलॉजिस्ट से दूसरी राय लें",
        "opinion_body": "दूसरी राय का मतलब है कि कोई दूसरा रेडियोलॉजिस्ट वही स्कैन तस्वीरें देखकर "
        "अपनी रिपोर्ट लिखता है। तस्वीरों को देखने का यही ईमानदार तरीका है — मेडीलेंस यह नहीं कर सकता। "
        "नीचे भारत की कुछ सेवाएँ हैं जो ऑनलाइन भेजे गए CT/MRI स्कैन पढ़ती हैं। मेडीलेंस इनमें से "
        "किसी से जुड़ा नहीं है, इसलिए उनकी मौजूदा कीमत और समय उनकी वेबसाइट पर देखें।",
        "opinion_note": "आप उस डॉक्टर से भी रेफ़रल माँग सकते हैं जिसने स्कैन करवाया, या अपने अस्पताल "
        "के रेडियोलॉजी विभाग में पूछ सकते हैं।",
    },
    "or": {
        "viewer_title": "ସ୍କାନ ଛବି",
        "viewer_note": "ଏହା ଆପଣଙ୍କ ସ୍କାନ, ଯାହା ଆପଣ ଡାକ୍ତରଙ୍କ ସହ ଦେଖିପାରିବେ ବୋଲି ଦେଖାଯାଇଛି। "
        "ମେଡିଲେନ୍ସ ଛବି ପଢ଼େ ନାହିଁ ଓ ଏଥିରେ କଣ ଦେଖାଯାଉଛି କହିପାରେ ନାହିଁ।",
        "viewer_hint": "ଘୁଞ୍ଚାଇବାକୁ ଟାଣନ୍ତୁ · ଜୁମ ଓ ସେଟିଂ ପାଇଁ ତଳେ ଥିବା ନିୟନ୍ତ୍ରଣ",
        "viewer_zoom": "ଜୁମ",
        "viewer_brightness": "ଉଜ୍ଜ୍ୱଳତା",
        "viewer_contrast": "କଣ୍ଟ୍ରାସ୍ଟ",
        "viewer_rotate": "ଘୂରାନ୍ତୁ",
        "viewer_reset": "ରିସେଟ",
        "viewer_full": "ପୂର୍ଣ୍ଣ ଆକାରରେ ଖୋଲନ୍ତୁ",
        "viewer_close": "ବନ୍ଦ କରନ୍ତୁ",
        "opinion_title": "ରେଡିଓଲୋଜିଷ୍ଟଙ୍କଠାରୁ ଦ୍ୱିତୀୟ ମତ ନିଅନ୍ତୁ",
        "opinion_body": "ଦ୍ୱିତୀୟ ମତ ଅର୍ଥ ଅନ୍ୟ ଜଣେ ରେଡିଓଲୋଜିଷ୍ଟ ସେହି ସ୍କାନ ଛବି ଦେଖି ନିଜର "
        "ରିପୋର୍ଟ ଲେଖନ୍ତି। ଛବି ଦେଖିବାର ଏହା ହିଁ ସଚ୍ଚା ଉପାୟ — ମେଡିଲେନ୍ସ ଏହା କରିପାରେ ନାହିଁ। ତଳେ "
        "ଭାରତର କିଛି ସେବା ଅଛି ଯାହା ଅନଲାଇନ ପଠାଯାଇଥିବା CT/MRI ସ୍କାନ ପଢ଼େ। ମେଡିଲେନ୍ସ ସେଗୁଡ଼ିକ ସହ "
        "ଯୋଡ଼ା ନାହିଁ, ତେଣୁ ସେମାନଙ୍କ ବର୍ତ୍ତମାନ ମୂଲ୍ୟ ଓ ସମୟ ସେମାନଙ୍କ ୱେବସାଇଟରେ ଦେଖନ୍ତୁ।",
        "opinion_note": "ଯେଉଁ ଡାକ୍ତର ସ୍କାନ କରାଇଥିଲେ ସେମାନଙ୍କଠାରୁ ରେଫରାଲ ମାଗିପାରନ୍ତି, କିମ୍ବା "
        "ଆପଣଙ୍କ ହସ୍ପିଟାଲର ରେଡିଓଲୋଜି ବିଭାଗରେ ପଚାରିପାରନ୍ତୁ।",
    },
}


def labels(lang):
    """The viewer and second-opinion wording in the chosen language."""
    return LABELS.get(normalise(lang), LABELS["en"])
