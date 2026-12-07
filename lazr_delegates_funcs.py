"""مولّد تلقائياً — مكتبة lazr_delegates لـ APL.

مكتبة lazr_delegates للغة APL.

الأسماء مأخوذة من سطح الحزمة العام lazr.delegates: كل اسم عام بيترجم لمسار Python كامل
وبيشير لكائن حقيقي في الحزمة، حتى لو كان معرّف في موديول داخلي.
"""

import re

LAZR_DELEGATES_FUNCS = {
    "لازر_ديلغيتس_باسثراوغ": "lazr.delegates.Passthrough",
    "لازر_ديلغيتس_ديليجات_إلى": "lazr.delegates.delegate_to",
}

LAZR_DELEGATES_CONSTS = {
}

IMPORT_MODULES = ['lazr.delegates']
IMPORT_CHECK = r"(?<![\w.])(?:lazr.delegates)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAZR_DELEGATES_HELP = [
    "# lazr_delegates - مكتبة lazr_delegates للغة APL",
]

_LAZR_DELEGATES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lazr_delegates_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAZR_DELEGATES_CONSTS:
        return LAZR_DELEGATES_CONSTS[word]
    if word in LAZR_DELEGATES_FUNCS:
        return LAZR_DELEGATES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAZR_DELEGATES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAZR_DELEGATES_TOKEN.sub(_lazr_delegates_replace, text)
