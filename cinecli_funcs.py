"""مولّد تلقائياً — مكتبة cinecli لـ APL.

مكتبة cinecli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cinecli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CINECLI_FUNCS = {
    "سينيكلي_إعداد_حمّل_إعداد": "cinecli.config.load_config",
    "سينيكلي_ابي_جلب_موفي_ديتيلس": "cinecli.api.get_movie_details",
    "سينيكلي_ابي_سيرتش_موفيس": "cinecli.api.search_movies",
    "سينيكلي_كلي_سيرتش": "cinecli.cli.search",
    "سينيكلي_كلي_واتش": "cinecli.cli.watch",
    "سينيكلي_كلي_ينتيراكتيف": "cinecli.cli.interactive",
    "سينيكلي_ماجنيتس_افتح_ماجنيت": "cinecli.magnets.open_magnet",
    "سينيكلي_ماجنيتس_بويلد_ماجنيت": "cinecli.magnets.build_magnet",
    "سينيكلي_ماجنيتس_دونلود_تورينت": "cinecli.magnets.download_torrent",
    "سينيكلي_ماجنيتس_سيليكت_بيست_تورينت": "cinecli.magnets.select_best_torrent",
    "سينيكلي_وي_شو_تورينتس": "cinecli.ui.show_torrents",
    "سينيكلي_وي_شو_موفي_ديتيلس": "cinecli.ui.show_movie_details",
    "سينيكلي_وي_شو_موفيس": "cinecli.ui.show_movies",
}

CINECLI_CONSTS = {
    "سينيكلي_ابي_BASE_URL": "cinecli.api.BASE_URL",
}

IMPORT_MODULES = ['cinecli', 'cinecli.api', 'cinecli.cli', 'cinecli.config', 'cinecli.magnets', 'cinecli.ui']
IMPORT_CHECK = r"(?<![\w.])(?:cinecli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CINECLI_HELP = [
    "# cinecli - مكتبة cinecli للغة APL",
]

_CINECLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cinecli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CINECLI_CONSTS:
        return CINECLI_CONSTS[word]
    if word in CINECLI_FUNCS:
        return CINECLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CINECLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CINECLI_TOKEN.sub(_cinecli_replace, text)
