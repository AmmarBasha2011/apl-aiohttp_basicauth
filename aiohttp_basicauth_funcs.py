"""مولّد تلقائياً — مكتبة aiohttp_basicauth لـ APL.

مكتبة aiohttp_basicauth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiohttp_basicauth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOHTTP_BASICAUTH_FUNCS = {
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار": "aiohttp_basicauth.BasicAuthMiddleware",
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار_اوثينتيكات": "aiohttp_basicauth.BasicAuthMiddleware.authenticate",
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار_بارس_اوث_هيدير": "aiohttp_basicauth.BasicAuthMiddleware.parse_auth_header",
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار_تشالينج": "aiohttp_basicauth.BasicAuthMiddleware.challenge",
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار_تشيك_كريدينتيالس": "aiohttp_basicauth.BasicAuthMiddleware.check_credentials",
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار_ريكويريد": "aiohttp_basicauth.BasicAuthMiddleware.required",
    "يوهتب_باسيكاوث_باسيك_اوث_ميدليوار_يجنور": "aiohttp_basicauth.BasicAuthMiddleware.ignore",
}

AIOHTTP_BASICAUTH_CONSTS = {
}

IMPORT_MODULES = ['aiohttp_basicauth']
IMPORT_CHECK = r"(?<![\w.])(?:aiohttp_basicauth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOHTTP_BASICAUTH_HELP = [
    "# aiohttp_basicauth - مكتبة aiohttp_basicauth للغة APL",
]

_AIOHTTP_BASICAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiohttp_basicauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOHTTP_BASICAUTH_CONSTS:
        return AIOHTTP_BASICAUTH_CONSTS[word]
    if word in AIOHTTP_BASICAUTH_FUNCS:
        return AIOHTTP_BASICAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOHTTP_BASICAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOHTTP_BASICAUTH_TOKEN.sub(_aiohttp_basicauth_replace, text)
