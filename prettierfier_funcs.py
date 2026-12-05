"""مولّد تلقائياً — مكتبة prettierfier لـ APL.

مكتبة prettierfier للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prettierfier، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRETTIERFIER_FUNCS = {
    "بريتيرفير_بريتيرفير_ابلي_ري_سوبس": "prettierfier.prettierfier.apply_re_subs",
    "بريتيرفير_بريتيرفير_بريتيفي_كسمل": "prettierfier.prettierfier.prettify_xml",
    "بريتيرفير_بريتيرفير_بريتيفي_هتمل": "prettierfier.prettierfier.prettify_html",
    "بريتيرفير_بريتيرفير_ريج_يكس_سوب": "prettierfier.prettierfier.RegExSub",
    "بريتيرفير_بريتيرفير_ريج_يكس_سوب_سوب": "prettierfier.prettierfier.RegExSub.sub",
}

PRETTIERFIER_CONSTS = {
}

IMPORT_MODULES = ['prettierfier', 'prettierfier.prettierfier']
IMPORT_CHECK = r"(?<![\w.])(?:prettierfier)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRETTIERFIER_HELP = [
    "# prettierfier - مكتبة prettierfier للغة APL",
]

_PRETTIERFIER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prettierfier_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRETTIERFIER_CONSTS:
        return PRETTIERFIER_CONSTS[word]
    if word in PRETTIERFIER_FUNCS:
        return PRETTIERFIER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRETTIERFIER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRETTIERFIER_TOKEN.sub(_prettierfier_replace, text)
