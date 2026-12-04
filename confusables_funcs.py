"""مولّد تلقائياً — مكتبة confusables لـ APL.

مكتبة confusables للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية confusables، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFUSABLES_FUNCS = {
    "كونفوسابليس_كونفوسابل_تشاراكتيرس": "confusables.confusable_characters",
    "كونفوسابليس_كونفوسابل_ريجيكس": "confusables.confusable_regex",
    "كونفوسابليس_نورماليز": "confusables.normalize",
    "كونفوسابليس_هل_كونفوسابل": "confusables.is_confusable",
    "كونفوسابليس_وتيلس_هل_اسي": "confusables.utils.is_ascii",
}

CONFUSABLES_CONSTS = {
    "كونفوسابليس_إعداد_MAX_سيميلاريتي_DEPTH": "confusables.config.MAX_SIMILARITY_DEPTH",
    "كونفوسابليس_إعداد_كوستوم_كونفوسابل_PATH": "confusables.config.CUSTOM_CONFUSABLE_PATH",
    "كونفوسابليس_إعداد_كونفوسابل_مابينج_PATH": "confusables.config.CONFUSABLE_MAPPING_PATH",
    "كونفوسابليس_إعداد_كونفوسابليس_PATH": "confusables.config.CONFUSABLES_PATH",
    "كونفوسابليس_كونفوسابل_مابينج_PATH": "confusables.CONFUSABLE_MAPPING_PATH",
}

IMPORT_MODULES = ['confusables', 'confusables.config', 'confusables.utils']
IMPORT_CHECK = r"(?<![\w.])(?:confusables)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFUSABLES_HELP = [
    "# confusables - مكتبة confusables للغة APL",
]

_CONFUSABLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _confusables_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFUSABLES_CONSTS:
        return CONFUSABLES_CONSTS[word]
    if word in CONFUSABLES_FUNCS:
        return CONFUSABLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFUSABLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFUSABLES_TOKEN.sub(_confusables_replace, text)
