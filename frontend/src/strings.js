const STRINGS = {
  en: {
    tagline: "Lab reports, decoded",
    eyebrow: "Personal health workspace",
    new_analysis: "New analysis",
    sign_out: "Sign out",
    lang_label: "Explanation language",
    disclaimer:
      "MediLens explains reports. It is not a diagnosis and does not replace a doctor.",

    nav_dashboard: "Dashboard",
    nav_analyze: "Analyze report",
    nav_reports: "My reports",
    nav_compare: "Compare reports",
    nav_trends: "Trends",
    nav_ask: "Ask your report",
    nav_library: "Test library",

    title_dashboard: "Overview",
    title_analyze: "Analyze a report",
    title_reports: "My reports",
    title_detail: "Report breakdown",
    title_compare: "Compare two reports",
    title_trends: "Marker trends",
    title_ask: "Ask your report",
    title_library: "Test library",

    report_date: "Report date {date}",
    patient: "Patient {name}",
    age_yrs: "{age} yrs",
    markers_read: "markers read",
    outside_range: "outside range",
    urgent: "urgent",
    ask_button: "Ask about this report",
    delete_button: "Delete report",
    breakdown_title: "Marker breakdown",
    breakdown_hint: "Tap any row for the plain-language explanation.",
    col_marker: "Marker",
    col_result: "Result",
    col_reference: "Reference",
    col_status: "Status",
    missing_title: "Not tested in this report",
    missing_body:
      "These common screening markers were not reported here. That is not a finding — it only means the laboratory did not measure them.",
    ambiguous_title: "Values we could not read",
    ambiguous_body:
      "These lines mention a known marker but no usable number, so they were left out of the analysis instead of being guessed.",
    source_title: "Source text",
    show_text: "Show extracted text",
    hide_text: "Hide extracted text",
    back_all_reports: "← All reports",
    delete_confirm: "Delete this report and its results? This cannot be undone.",
    unavailable_title: "Report unavailable",
    back_to_reports: "Back to reports",
  },
  hi: {
    tagline: "लैब रिपोर्ट, आसान भाषा में",
    eyebrow: "व्यक्तिगत स्वास्थ्य कार्यक्षेत्र",
    new_analysis: "नई जाँच",
    sign_out: "साइन आउट",
    lang_label: "व्याख्या की भाषा",
    disclaimer:
      "मेडीलेंस रिपोर्ट समझाता है। यह निदान नहीं है और डॉक्टर का विकल्प नहीं है।",

    nav_dashboard: "डैशबोर्ड",
    nav_analyze: "रिपोर्ट जाँचें",
    nav_reports: "मेरी रिपोर्टें",
    nav_compare: "रिपोर्ट तुलना",
    nav_trends: "रुझान",
    nav_ask: "रिपोर्ट से पूछें",
    nav_library: "जाँच पुस्तकालय",

    title_dashboard: "अवलोकन",
    title_analyze: "रिपोर्ट का विश्लेषण",
    title_reports: "मेरी रिपोर्टें",
    title_detail: "रिपोर्ट विवरण",
    title_compare: "दो रिपोर्टों की तुलना",
    title_trends: "जाँच के रुझान",
    title_ask: "अपनी रिपोर्ट से पूछें",
    title_library: "जाँच पुस्तकालय",

    report_date: "रिपोर्ट की तारीख {date}",
    patient: "मरीज़ {name}",
    age_yrs: "{age} वर्ष",
    markers_read: "जाँचें पढ़ीं",
    outside_range: "सीमा से बाहर",
    urgent: "तुरंत ध्यान",
    ask_button: "इस रिपोर्ट के बारे में पूछें",
    delete_button: "रिपोर्ट हटाएँ",
    breakdown_title: "जाँचों का विवरण",
    breakdown_hint: "सरल भाषा में समझाने के लिए किसी भी पंक्ति पर टैप करें।",
    col_marker: "जाँच",
    col_result: "परिणाम",
    col_reference: "सामान्य सीमा",
    col_status: "स्थिति",
    missing_title: "इस रिपोर्ट में जाँची नहीं गई",
    missing_body:
      "ये सामान्य स्क्रीनिंग जाँचें यहाँ रिपोर्ट नहीं हुईं। यह कोई निष्कर्ष नहीं है — इसका मतलब केवल यह है कि लैब ने इन्हें नहीं मापा।",
    ambiguous_title: "जो मान पढ़े नहीं जा सके",
    ambiguous_body:
      "इन पंक्तियों में किसी जानी-पहचानी जाँच का नाम है पर कोई उपयोगी संख्या नहीं, इसलिए अनुमान लगाने के बजाय इन्हें विश्लेषण से बाहर रखा गया।",
    source_title: "मूल टेक्स्ट",
    show_text: "निकाला गया टेक्स्ट दिखाएँ",
    hide_text: "निकाला गया टेक्स्ट छिपाएँ",
    back_all_reports: "← सभी रिपोर्टें",
    delete_confirm: "यह रिपोर्ट और इसके परिणाम हटाएँ? इसे वापस नहीं लाया जा सकता।",
    unavailable_title: "रिपोर्ट उपलब्ध नहीं",
    back_to_reports: "रिपोर्टों पर वापस जाएँ",
  },
  or: {
    tagline: "ଲାବ ରିପୋର୍ଟ, ସହଜ ଭାଷାରେ",
    eyebrow: "ବ୍ୟକ୍ତିଗତ ସ୍ୱାସ୍ଥ୍ୟ କାର୍ଯ୍ୟକ୍ଷେତ୍ର",
    new_analysis: "ନୂଆ ବିଶ୍ଳେଷଣ",
    sign_out: "ସାଇନ ଆଉଟ",
    lang_label: "ବ୍ୟାଖ୍ୟାର ଭାଷା",
    disclaimer: "ମେଡିଲେନ୍ସ ରିପୋର୍ଟ ବୁଝାଏ। ଏହା ନିଦାନ ନୁହେଁ ଓ ଡାକ୍ତରଙ୍କ ବିକଳ୍ପ ନୁହେଁ।",

    nav_dashboard: "ଡ୍ୟାସବୋର୍ଡ",
    nav_analyze: "ରିପୋର୍ଟ ଯାଞ୍ଚ କରନ୍ତୁ",
    nav_reports: "ମୋର ରିପୋର୍ଟ",
    nav_compare: "ରିପୋର୍ଟ ତୁଳନା",
    nav_trends: "ପ୍ରବୃତ୍ତି",
    nav_ask: "ରିପୋର୍ଟକୁ ପଚାରନ୍ତୁ",
    nav_library: "ପରୀକ୍ଷା ପୁସ୍ତକାଳୟ",

    title_dashboard: "ସମୀକ୍ଷା",
    title_analyze: "ରିପୋର୍ଟ ବିଶ୍ଳେଷଣ",
    title_reports: "ମୋର ରିପୋର୍ଟଗୁଡ଼ିକ",
    title_detail: "ରିପୋର୍ଟ ବିବରଣୀ",
    title_compare: "ଦୁଇଟି ରିପୋର୍ଟ ତୁଳନା",
    title_trends: "ମାର୍କର ପ୍ରବୃତ୍ତି",
    title_ask: "ଆପଣଙ୍କ ରିପୋର୍ଟକୁ ପଚାରନ୍ତୁ",
    title_library: "ପରୀକ୍ଷା ପୁସ୍ତକାଳୟ",

    report_date: "ରିପୋର୍ଟ ତାରିଖ {date}",
    patient: "ରୋଗୀ {name}",
    age_yrs: "{age} ବର୍ଷ",
    markers_read: "ମାର୍କର ପଢ଼ାଯାଇଛି",
    outside_range: "ସୀମା ବାହାରେ",
    urgent: "ତୁରନ୍ତ",
    ask_button: "ଏହି ରିପୋର୍ଟ ବିଷୟରେ ପଚାରନ୍ତୁ",
    delete_button: "ରିପୋର୍ଟ ଡିଲିଟ କରନ୍ତୁ",
    breakdown_title: "ମାର୍କର ବିବରଣୀ",
    breakdown_hint: "ସରଳ ଭାଷାର ବ୍ୟାଖ୍ୟା ପାଇଁ ଯେକୌଣସି ଧାଡ଼ିରେ ଟ୍ୟାପ କରନ୍ତୁ।",
    col_marker: "ମାର୍କର",
    col_result: "ଫଳାଫଳ",
    col_reference: "ସନ୍ଦର୍ଭ ସୀମା",
    col_status: "ସ୍ଥିତି",
    missing_title: "ଏହି ରିପୋର୍ଟରେ ପରୀକ୍ଷା ହୋଇନାହିଁ",
    missing_body:
      "ଏହି ସାଧାରଣ ସ୍କ୍ରିନିଂ ମାର୍କରଗୁଡ଼ିକ ଏଠାରେ ରିପୋର୍ଟ ହୋଇନାହିଁ। ଏହା କୌଣସି ନିଷ୍କର୍ଷ ନୁହେଁ — କେବଳ ଲାବ ଏଗୁଡ଼ିକୁ ମାପି ନାହିଁ।",
    ambiguous_title: "ଯେଉଁ ମୂଲ୍ୟ ପଢ଼ାଯାଇପାରିଲା ନାହିଁ",
    ambiguous_body:
      "ଏହି ଧାଡ଼ିଗୁଡ଼ିକରେ ଜଣାଶୁଣା ମାର୍କରର ନାମ ଅଛି କିନ୍ତୁ ବ୍ୟବହାରଯୋଗ୍ୟ ସଂଖ୍ୟା ନାହିଁ, ତେଣୁ ଅନୁମାନ ନ କରି ସେଗୁଡ଼ିକୁ ବିଶ୍ଳେଷଣରୁ ବାଦ ଦିଆଯାଇଛି।",
    source_title: "ମୂଳ ପାଠ୍ୟ",
    show_text: "ବାହାର କରାଯାଇଥିବା ପାଠ୍ୟ ଦେଖାନ୍ତୁ",
    hide_text: "ବାହାର କରାଯାଇଥିବା ପାଠ୍ୟ ଲୁଚାନ୍ତୁ",
    back_all_reports: "← ସମସ୍ତ ରିପୋର୍ଟ",
    delete_confirm: "ଏହି ରିପୋର୍ଟ ଓ ଏହାର ଫଳାଫଳ ଡିଲିଟ କରିବେ? ଏହା ପୁନଃ ଫେରାଇ ହେବ ନାହିଁ।",
    unavailable_title: "ରିପୋର୍ଟ ଉପଲବ୍ଧ ନାହିଁ",
    back_to_reports: "ରିପୋର୍ଟକୁ ଫେରନ୍ତୁ",
  },
};

export function strings(lang) {
  return STRINGS[lang] || STRINGS.en;
}

export function t(lang, key, values) {
  const dict = strings(lang);
  const text = dict[key] ?? STRINGS.en[key] ?? key;
  if (!values) return text;
  return text.replace(/\{(\w+)\}/g, (match, name) =>
    values[name] === undefined ? match : String(values[name])
  );
}
