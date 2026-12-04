"""مولّد تلقائياً — مكتبة envyaml لـ APL.

مكتبة envyaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية envyaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENVYAML_FUNCS = {
    "ينفيامل_ينفيامل_ينف_YAML": "envyaml.envyaml.EnvYAML",
    "ينفيامل_ينفيامل_ينف_YAML_جلب": "envyaml.envyaml.EnvYAML.get",
    "ينفيامل_ينفيامل_ينف_YAML_فورمات": "envyaml.envyaml.EnvYAML.format",
    "ينفيامل_ينفيامل_ينف_YAML_مفاتيح": "envyaml.envyaml.EnvYAML.keys",
    "ينفيامل_ينفيامل_ينف_YAML_يكسبورت": "envyaml.envyaml.EnvYAML.export",
    "ينفيامل_ينفيامل_ينف_YAML_ينفيرون": "envyaml.envyaml.EnvYAML.environ",
}

ENVYAML_CONSTS = {
    "ينفيامل_ينفيامل_ينف_YAML_افتراضي_ENV_FILE": "envyaml.envyaml.EnvYAML.DEFAULT_ENV_FILE",
    "ينفيامل_ينفيامل_ينف_YAML_افتراضي_ENV_YAML_FILE": "envyaml.envyaml.EnvYAML.DEFAULT_ENV_YAML_FILE",
    "ينفيامل_ينفيامل_ينف_YAML_ينفيامل_صارم_ديسابل": "envyaml.envyaml.EnvYAML.ENVYAML_STRICT_DISABLE",
}

IMPORT_MODULES = ['envyaml', 'envyaml.envyaml']
IMPORT_CHECK = r"(?<![\w.])(?:envyaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENVYAML_HELP = [
    "# envyaml - مكتبة envyaml للغة APL",
]

_ENVYAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _envyaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENVYAML_CONSTS:
        return ENVYAML_CONSTS[word]
    if word in ENVYAML_FUNCS:
        return ENVYAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENVYAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENVYAML_TOKEN.sub(_envyaml_replace, text)
