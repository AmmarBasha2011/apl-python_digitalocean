"""مولّد تلقائياً — مكتبة python_digitalocean لـ APL.

مكتبة digitalocean للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية digitalocean، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_DIGITALOCEAN_FUNCS = {
    "ديجيتالوسين_بيانات_اقرأ_خطأ": "digitalocean.DataReadError",
    "ديجيتالوسين_توكين_خطأ": "digitalocean.TokenError",
    "ديجيتالوسين_خطأ": "digitalocean.Error",
    "ديجيتالوسين_ميتاداتا_ميتاداتا": "digitalocean.Metadata.Metadata",
    "ديجيتالوسين_ميتاداتا_ميتاداتا_جلب_بيانات": "digitalocean.Metadata.Metadata.get_data",
    "ديجيتالوسين_ميتاداتا_ميتاداتا_حمّل": "digitalocean.Metadata.Metadata.load",
    "ديجيتالوسين_نهاية_بوينت_خطأ": "digitalocean.EndPointError",
    "ديجيتالوسين_نوت_فاوند_خطأ": "digitalocean.NotFoundError",
}

PYTHON_DIGITALOCEAN_CONSTS = {
}

IMPORT_MODULES = ['digitalocean', 'digitalocean.Account', 'digitalocean.Action', 'digitalocean.Balance', 'digitalocean.Certificate', 'digitalocean.Domain', 'digitalocean.Droplet', 'digitalocean.Firewall', 'digitalocean.FloatingIP', 'digitalocean.Image', 'digitalocean.Kernel', 'digitalocean.LoadBalancer', 'digitalocean.Manager', 'digitalocean.Metadata', 'digitalocean.Project', 'digitalocean.Record', 'digitalocean.Region', 'digitalocean.SSHKey', 'digitalocean.Size', 'digitalocean.Snapshot', 'digitalocean.Tag', 'digitalocean.VPC', 'digitalocean.Volume']
IMPORT_CHECK = r"(?<![\w.])(?:digitalocean)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_DIGITALOCEAN_HELP = [
    "# python_digitalocean - مكتبة digitalocean للغة APL",
]

_PYTHON_DIGITALOCEAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_digitalocean_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_DIGITALOCEAN_CONSTS:
        return PYTHON_DIGITALOCEAN_CONSTS[word]
    if word in PYTHON_DIGITALOCEAN_FUNCS:
        return PYTHON_DIGITALOCEAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_DIGITALOCEAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_DIGITALOCEAN_TOKEN.sub(_python_digitalocean_replace, text)
