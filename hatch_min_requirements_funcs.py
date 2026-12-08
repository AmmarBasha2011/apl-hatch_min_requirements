"""مولّد تلقائياً — مكتبة hatch_min_requirements لـ APL.

مكتبة hatch_min_requirements للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hatch_min_requirements، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HATCH_MIN_REQUIREMENTS_FUNCS = {
    "هاتش_أدنى_ريكويريمينتس_أدنى_ريكويريمينتس_ميتاداتا_هوك": "hatch_min_requirements.MinRequirementsMetadataHook",
    "هاتش_أدنى_ريكويريمينتس_أدنى_ريكويريمينتس_ميتاداتا_هوك_حدّث": "hatch_min_requirements.MinRequirementsMetadataHook.update",
    "هاتش_أدنى_ريكويريمينتس_باتش_بيبروجيكت": "hatch_min_requirements.patch_pyproject",
    "هاتش_أدنى_ريكويريمينتس_هاتش_ريجيستير_ميتاداتا_هوك": "hatch_min_requirements.hatch_register_metadata_hook",
    "هاتش_أدنى_ريكويريمينتس_وتيل_أدنى_كومباتيبل_فيرسيون_وفلين": "hatch_min_requirements.util.min_compatible_version_offline",
    "هاتش_أدنى_ريكويريمينتس_وتيل_سوب_أدنى_كومباتيبل_فيرسيون": "hatch_min_requirements.util.sub_min_compatible_version",
    "هاتش_أدنى_ريكويريمينتس_وتيل_فيتش_أدنى_كومباتيبل_فيرسيون": "hatch_min_requirements.util.fetch_min_compatible_version",
    "هاتش_أدنى_ريكويريمينتس_وتيل_فيرسيون_هل_كومباتيبل": "hatch_min_requirements.util.version_is_compatible",
}

HATCH_MIN_REQUIREMENTS_CONSTS = {
    "هاتش_أدنى_ريكويريمينتس_MIN_REQS_EXTRA": "hatch_min_requirements.MIN_REQS_EXTRA",
    "هاتش_أدنى_ريكويريمينتس_أدنى_ريكويريمينتس_ميتاداتا_هوك_بلوجين_NAME": "hatch_min_requirements.MinRequirementsMetadataHook.PLUGIN_NAME",
    "هاتش_أدنى_ريكويريمينتس_وتيل_PIN_ونكونسترينيد": "hatch_min_requirements.util.PIN_UNCONSTRAINED",
    "هاتش_أدنى_ريكويريمينتس_وتيل_TYPE_تشيكينج": "hatch_min_requirements.util.TYPE_CHECKING",
    "هاتش_أدنى_ريكويريمينتس_وتيل_وفلين": "hatch_min_requirements.util.OFFLINE",
}

IMPORT_MODULES = ['hatch_min_requirements', 'hatch_min_requirements.util']
IMPORT_CHECK = r"(?<![\w.])(?:hatch_min_requirements)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HATCH_MIN_REQUIREMENTS_HELP = [
    "# hatch_min_requirements - مكتبة hatch_min_requirements للغة APL",
]

_HATCH_MIN_REQUIREMENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hatch_min_requirements_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HATCH_MIN_REQUIREMENTS_CONSTS:
        return HATCH_MIN_REQUIREMENTS_CONSTS[word]
    if word in HATCH_MIN_REQUIREMENTS_FUNCS:
        return HATCH_MIN_REQUIREMENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HATCH_MIN_REQUIREMENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HATCH_MIN_REQUIREMENTS_TOKEN.sub(_hatch_min_requirements_replace, text)
