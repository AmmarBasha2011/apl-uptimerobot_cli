"""مولّد تلقائياً — مكتبة uptimerobot_cli لـ APL.

مكتبة uptimerobot_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uptimerobot_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UPTIMEROBOT_CLI_FUNCS = {
    "وبتيميروبوت_كلي_وتر_ابلي_اليرت_كونتاكتس": "uptimerobot_cli.utr.apply_alert_contacts",
    "وبتيميروبوت_كلي_وتر_ابلي_بسبس": "uptimerobot_cli.utr.apply_psps",
    "وبتيميروبوت_كلي_وتر_ابلي_مونيتورس": "uptimerobot_cli.utr.apply_monitors",
    "وبتيميروبوت_كلي_وتر_ابلي_مويندوس": "uptimerobot_cli.utr.apply_mwindows",
    "وبتيميروبوت_كلي_وتر_بارس_ارجس": "uptimerobot_cli.utr.parse_args",
    "وبتيميروبوت_كلي_وتر_بارس_اند_بريبروسيس_يامل": "uptimerobot_cli.utr.parse_and_preprocess_yaml",
    "وبتيميروبوت_كلي_وتر_جلب_اكاونت_ديتيلس": "uptimerobot_cli.utr.get_account_details",
    "وبتيميروبوت_كلي_وتر_جلب_اليرت_كونتاكتس": "uptimerobot_cli.utr.get_alert_contacts",
    "وبتيميروبوت_كلي_وتر_جلب_بسبس": "uptimerobot_cli.utr.get_psps",
    "وبتيميروبوت_كلي_وتر_جلب_مونيتورس": "uptimerobot_cli.utr.get_monitors",
    "وبتيميروبوت_كلي_وتر_جلب_مويندوس": "uptimerobot_cli.utr.get_mwindows",
    "وبتيميروبوت_كلي_وتر_ضبط_بسبس": "uptimerobot_cli.utr.set_psps",
    "وبتيميروبوت_كلي_وتر_ضبط_مونيتورس": "uptimerobot_cli.utr.set_monitors",
    "وبتيميروبوت_كلي_وتر_مين": "uptimerobot_cli.utr.main",
    "وبتيميروبوت_كلي_وتر_ونكنون_كوماند": "uptimerobot_cli.utr.unknown_command",
}

UPTIMEROBOT_CLI_CONSTS = {
    "وبتيميروبوت_كلي_وتر_افتراضي_API_KEY_FILE": "uptimerobot_cli.utr.DEFAULT_API_KEY_FILE",
    "وبتيميروبوت_كلي_وتر_افتراضي_لينجثي": "uptimerobot_cli.utr.DEFAULT_LENGTHY",
    "وبتيميروبوت_كلي_وتر_ديسكريبتيون": "uptimerobot_cli.utr.DESCRIPTION",
}

IMPORT_MODULES = ['uptimerobot_cli', 'uptimerobot_cli.utr']
IMPORT_CHECK = r"(?<![\w.])(?:uptimerobot_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UPTIMEROBOT_CLI_HELP = [
    "# uptimerobot_cli - مكتبة uptimerobot_cli للغة APL",
]

_UPTIMEROBOT_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uptimerobot_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UPTIMEROBOT_CLI_CONSTS:
        return UPTIMEROBOT_CLI_CONSTS[word]
    if word in UPTIMEROBOT_CLI_FUNCS:
        return UPTIMEROBOT_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UPTIMEROBOT_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UPTIMEROBOT_CLI_TOKEN.sub(_uptimerobot_cli_replace, text)
