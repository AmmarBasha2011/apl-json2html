"""مولّد تلقائياً — مكتبة json2html لـ APL.

مكتبة json2html للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json2html، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON2HTML_FUNCS = {
    "جسون_2_هتمل_جسونكونف_جسون_2_هتمل": "json2html.jsonconv.Json2Html",
    "جسون_2_هتمل_جسونكونف_جسون_2_هتمل_كولومن_هيديرس_فروم_قائمة_من_ديكتس": "json2html.jsonconv.Json2Html.column_headers_from_list_of_dicts",
    "جسون_2_هتمل_جسونكونف_جسون_2_هتمل_كونفيرت": "json2html.jsonconv.Json2Html.convert",
    "جسون_2_هتمل_جسونكونف_جسون_2_هتمل_كونفيرت_جسون_نود": "json2html.jsonconv.Json2Html.convert_json_node",
    "جسون_2_هتمل_جسونكونف_جسون_2_هتمل_كونفيرت_قائمة": "json2html.jsonconv.Json2Html.convert_list",
    "جسون_2_هتمل_جسونكونف_جسون_2_هتمل_كونفيرت_وبجيكت": "json2html.jsonconv.Json2Html.convert_object",
}

JSON2HTML_CONSTS = {
}

IMPORT_MODULES = ['json2html', 'json2html.jsonconv']
IMPORT_CHECK = r"(?<![\w.])(?:json2html)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON2HTML_HELP = [
    "# json2html - مكتبة json2html للغة APL",
]

_JSON2HTML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json2html_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON2HTML_CONSTS:
        return JSON2HTML_CONSTS[word]
    if word in JSON2HTML_FUNCS:
        return JSON2HTML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON2HTML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON2HTML_TOKEN.sub(_json2html_replace, text)
