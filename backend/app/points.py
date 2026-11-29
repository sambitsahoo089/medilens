"""Bullet-point report summary.

The report page shows the marker table first and then this bullet list: the
headline counts, each flagged marker with its range, what commonly causes it,
what generally helps, what was not tested, and the safety lines. Text is built
in the requested language, so switching the language in the top bar changes the
bullets together with the table.
"""

from .i18n import normalise

PHRASES = {
    "en": {
        "no_values": "No recognised lab values were found in this document.",
        "all_normal": "All {total} markers read from this report are inside their reference ranges.",
        "some_abnormal": "{abnormal} of the {total} markers read are outside their reference range.",
        "urgent": "{critical} of those are far outside the range and should be mentioned to a doctor first.",
        "in_range": "{normal} markers sit inside their ranges.",
        "high": "{name} is {value} {unit}, above the reference range of {low}–{high} {unit}.",
        "low": "{name} is {value} {unit}, below the reference range of {low}–{high} {unit}.",
        "critical": "{name} is {value} {unit}, far outside its {low}–{high} {unit} range — the most urgent value here.",
        "more_flagged": "{count} more markers are outside their ranges; the full list is in the breakdown above.",
        "cause": "Most often linked to: {cause}",
        "helps": "What usually helps: {helps}",
        "missing": "{count} common screening markers were not measured here, including {names}.",
        "unread": "{count} lines mentioned a marker but had no usable number, so they were left out.",
        "advice": "This is an explanation of the report, not a diagnosis. Confirm any flagged value with a doctor.",
        "no_self_medication": "Do not start, stop or change any medicine or supplement on your own — treatment decisions belong to a doctor.",
    },
    "hi": {
        "no_values": "इस दस्तावेज़ में कोई पहचानी गई जाँच नहीं मिली।",
        "all_normal": "इस रिपोर्ट में पढ़ी गई सभी {total} जाँचें अपनी सामान्य सीमा के भीतर हैं।",
        "some_abnormal": "पढ़ी गई {total} जाँचों में से {abnormal} सामान्य सीमा से बाहर हैं।",
        "urgent": "इनमें से {critical} सीमा से बहुत दूर हैं और इन्हें सबसे पहले डॉक्टर को बताना चाहिए।",
        "in_range": "{normal} जाँचें अपनी सामान्य सीमा के भीतर हैं।",
        "high": "{name} {value} {unit} है, जो सामान्य सीमा {low}–{high} {unit} से अधिक है।",
        "low": "{name} {value} {unit} है, जो सामान्य सीमा {low}–{high} {unit} से कम है।",
        "critical": "{name} {value} {unit} है, जो अपनी सामान्य सीमा {low}–{high} {unit} से बहुत दूर है — इस रिपोर्ट का सबसे ज़रूरी मान।",
        "more_flagged": "और {count} जाँचें सीमा से बाहर हैं; पूरी सूची ऊपर विवरण में है।",
        "cause": "अधिकतर इसका संबंध इससे होता है: {cause}",
        "helps": "सामान्य रूप से क्या मदद करता है: {helps}",
        "missing": "{count} सामान्य स्क्रीनिंग जाँचें यहाँ नहीं मापी गईं, जिनमें {names} शामिल हैं।",
        "unread": "{count} पंक्तियों में जाँच का नाम था पर उपयोगी संख्या नहीं, इसलिए उन्हें छोड़ दिया गया।",
        "advice": "यह रिपोर्ट की व्याख्या है, निदान नहीं। किसी भी चिह्नित मान की पुष्टि डॉक्टर से करें।",
        "no_self_medication": "कोई भी दवा या सप्लीमेंट अपने आप शुरू, बंद या बदलें नहीं — इलाज का निर्णय डॉक्टर का होता है।",
    },
    "or": {
        "no_values": "ଏହି ଡକ୍ୟୁମେଣ୍ଟରେ କୌଣସି ଜଣାଶୁଣା ଲାବ ମୂଲ୍ୟ ମିଳିଲା ନାହିଁ।",
        "all_normal": "ଏହି ରିପୋର୍ଟରୁ ପଢ଼ାଯାଇଥିବା ସମସ୍ତ {total} ମାର୍କର ସେମାନଙ୍କ ସନ୍ଦର୍ଭ ସୀମା ଭିତରେ ଅଛି।",
        "some_abnormal": "ପଢ଼ାଯାଇଥିବା {total} ମାର୍କର ମଧ୍ୟରୁ {abnormal} ସନ୍ଦର୍ଭ ସୀମା ବାହାରେ ଅଛି।",
        "urgent": "ସେଥିମଧ୍ୟରୁ {critical} ସୀମାରୁ ବହୁତ ଦୂରରେ ଅଛି ଏବଂ ପ୍ରଥମେ ଡାକ୍ତରଙ୍କୁ ଜଣାଇବା ଉଚିତ।",
        "in_range": "{normal} ମାର୍କର ସେମାନଙ୍କ ସନ୍ଦର୍ଭ ସୀମା ଭିତରେ ଅଛି।",
        "high": "{name} {value} {unit} ଅଛି, ଯାହା ସନ୍ଦର୍ଭ ସୀମା {low}–{high} {unit} ରୁ ଅଧିକ।",
        "low": "{name} {value} {unit} ଅଛି, ଯାହା ସନ୍ଦର୍ଭ ସୀମା {low}–{high} {unit} ରୁ କମ।",
        "critical": "{name} {value} {unit} ଅଛି, ଯାହା ଏହାର ସନ୍ଦର୍ଭ ସୀମା {low}–{high} {unit} ରୁ ବହୁତ ଦୂର — ଏହି ରିପୋର୍ଟର ସବୁଠାରୁ ଜରୁରୀ ମୂଲ୍ୟ।",
        "more_flagged": "ଆଉ {count} ମାର୍କର ସୀମା ବାହାରେ ଅଛି; ସମ୍ପୂର୍ଣ୍ଣ ତାଲିକା ଉପରର ବିବରଣୀରେ ଅଛି।",
        "cause": "ଅଧିକାଂଶ ସମୟରେ ଏହା ଏହା ସହ ଜଡ଼ିତ: {cause}",
        "helps": "ସାଧାରଣତଃ କଣ ସାହାଯ୍ୟ କରେ: {helps}",
        "missing": "{count} ସାଧାରଣ ସ୍କ୍ରିନିଂ ମାର୍କର ଏଠାରେ ମାପାଯାଇନାହିଁ, ଯେଉଁଥିରେ {names} ଅଛି।",
        "unread": "{count} ଧାଡ଼ିରେ ମାର୍କରର ନାମ ଥିଲା କିନ୍ତୁ ବ୍ୟବହାରଯୋଗ୍ୟ ସଂଖ୍ୟା ନଥିଲା, ତେଣୁ ସେଗୁଡ଼ିକ ବାଦ ଦିଆଯାଇଛି।",
        "advice": "ଏହା ରିପୋର୍ଟର ବ୍ୟାଖ୍ୟା, ନିଦାନ ନୁହେଁ। ଚିହ୍ନଟ ହୋଇଥିବା ମୂଲ୍ୟ ଡାକ୍ତରଙ୍କ ସହ ନିଶ୍ଚିତ କରନ୍ତୁ।",
        "no_self_medication": "କୌଣସି ଔଷଧ କିମ୍ବା ସପ୍ଲିମେଣ୍ଟ ନିଜେ ଆରମ୍ଭ, ବନ୍ଦ କିମ୍ବା ବଦଳାନ୍ତୁ ନାହିଁ — ଚିକିତ୍ସାର ନିଷ୍ପତ୍ତି ଡାକ୍ତରଙ୍କର।",
    },
}

# Cap on how many individual markers get their own bullets; the rest are counted.
MAX_MARKER_POINTS = 4


def _fmt(num):
    if num is None:
        return "–"
    value = float(num)
    if value == int(value):
        return str(int(value))
    return f"{value:g}"


def _phrase(lang, key, **values):
    text = PHRASES[normalise(lang)][key]
    return text.format(**values) if values else text


def summary_points(report, lang="en"):
    """Return the bullet list for a report payload, already in `lang`."""
    rows = report.get("results") or []
    total = report.get("total_tests") or len(rows)
    if not total:
        return [_phrase(lang, "no_values")]

    abnormal = [row for row in rows if row.get("status") in {"high", "low", "critical"}]
    critical = [row for row in rows if row.get("status") == "critical"]
    points = []

    if abnormal:
        points.append(_phrase(lang, "some_abnormal", total=total, abnormal=len(abnormal)))
        if critical:
            points.append(_phrase(lang, "urgent", critical=len(critical)))
    else:
        points.append(_phrase(lang, "all_normal", total=total))

    ordered = sorted(
        abnormal,
        key=lambda row: (row.get("status") != "critical", row.get("test_key") or ""),
    )
    for row in ordered[:MAX_MARKER_POINTS]:
        if row.get("status") == "critical":
            key = "critical"
        elif row.get("status") == "high":
            key = "high"
        else:
            key = "low"
        points.append(
            _phrase(
                lang,
                key,
                name=row.get("name") or row.get("test_key", ""),
                value=_fmt(row.get("value")),
                unit=row.get("unit") or "",
                low=_fmt(row.get("low")),
                high=_fmt(row.get("high")),
            )
        )
        # What commonly causes it and what generally helps, both already in `lang`.
        cause = (row.get("explanation") or "").strip()
        helps = (row.get("tips") or "").strip()
        if cause:
            points.append(_phrase(lang, "cause", cause=cause))
        if helps:
            points.append(_phrase(lang, "helps", helps=helps))
    if len(ordered) > MAX_MARKER_POINTS:
        points.append(_phrase(lang, "more_flagged", count=len(ordered) - MAX_MARKER_POINTS))

    in_range = total - len(abnormal)
    if in_range > 0 and abnormal:
        points.append(_phrase(lang, "in_range", normal=in_range))

    missing = report.get("missing") or []
    if missing:
        names = ", ".join(item.get("name", "") for item in missing[:3])
        points.append(_phrase(lang, "missing", count=len(missing), names=names))

    ambiguous = report.get("ambiguous") or []
    if ambiguous:
        points.append(_phrase(lang, "unread", count=len(ambiguous)))

    points.append(_phrase(lang, "no_self_medication"))
    points.append(_phrase(lang, "advice"))
    return [point.replace("  ", " ").strip() for point in points]
