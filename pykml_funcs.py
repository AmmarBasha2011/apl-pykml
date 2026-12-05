"""مولّد تلقائياً — مكتبة pykml لـ APL.

مكتبة pykml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pykml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYKML_FUNCS = {
    "بيكمل_بارسير_بارس": "pykml.parser.parse",
    "بيكمل_بارسير_ستشيما": "pykml.parser.Schema",
    "بيكمل_بارسير_ستشيما_اسيرت_فاليد": "pykml.parser.Schema.assertValid",
    "بيكمل_بارسير_ستشيما_فاليدات": "pykml.parser.Schema.validate",
    "بيكمل_بارسير_فاليدات_كمل": "pykml.parser.validate_kml",
    "بيكمل_بارسير_فرومسترينج": "pykml.parser.fromstring",
    "بيكمل_فاكتوري_اكتب_بيثون_سكريبت_فور_كمل_دوكومينت": "pykml.factory.write_python_script_for_kml_document",
    "بيكمل_فاكتوري_جلب_فاكتوري_وبجيكت_اسم": "pykml.factory.get_factory_object_name",
    "بيكمل_فاكتوري_كمل_2_بيكمل": "pykml.factory.kml2pykml",
    "بيكمل_هيلبيرس_سيبارات_ناميسباك": "pykml.helpers.separate_namespace",
    "بيكمل_هيلبيرس_ضبط_أقصى_ديسيمال_بلاسيس": "pykml.helpers.set_max_decimal_places",
    "بيكمل_وتيل_إلى_وكت_قائمة": "pykml.util.to_wkt_list",
    "بيكمل_وتيل_عدد_يليمينتس": "pykml.util.count_elements",
    "بيكمل_وتيل_فورمات_كسمل_ويث_كداتا": "pykml.util.format_xml_with_cdata",
    "بيكمل_وتيل_كسف_2_كمل": "pykml.util.csv2kml",
    "بيكمل_وتيل_كلين_كسمل_نص": "pykml.util.clean_xml_string",
    "بيكمل_وتيل_كونفيرت_كسف_إلى_كمل": "pykml.util.convert_csv_to_kml",
    "بيكمل_وتيل_وراب_انجل_180": "pykml.util.wrap_angle180",
}

PYKML_CONSTS = {
    "بيكمل_بارسير_وجكمل_ستشيما": "pykml.parser.OGCKML_SCHEMA",
}

IMPORT_MODULES = ['pykml', 'pykml.factory', 'pykml.helpers', 'pykml.parser', 'pykml.util']
IMPORT_CHECK = r"(?<![\w.])(?:pykml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYKML_HELP = [
    "# pykml - مكتبة pykml للغة APL",
]

_PYKML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pykml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYKML_CONSTS:
        return PYKML_CONSTS[word]
    if word in PYKML_FUNCS:
        return PYKML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYKML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYKML_TOKEN.sub(_pykml_replace, text)
