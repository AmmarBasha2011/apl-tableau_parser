"""مولّد تلقائياً — مكتبة tableau_parser لـ APL.

مكتبة tableau_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tableau_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABLEAU_PARSER_FUNCS = {
    "تابليو_بارسير_بارسير_اناليز_تابليو_وركبوك": "tableau_parser.parser.analyze_tableau_workbook",
    "تابليو_بارسير_بارسير_بارسينج_خطأ": "tableau_parser.parser.ParsingError",
    "تابليو_بارسير_بارسير_تابليو_بارسير": "tableau_parser.parser.TableauParser",
    "تابليو_بارسير_بارسير_تابليو_بارسير_بارس": "tableau_parser.parser.TableauParser.parse",
    "تابليو_بارسير_بارسير_تابليو_بارسير_خطأ": "tableau_parser.parser.TableauParserError",
    "تابليو_بارسير_بارسير_تابليو_وركبوك_اناليزير": "tableau_parser.parser.TableauWorkbookAnalyzer",
    "تابليو_بارسير_بارسير_تابليو_وركبوك_اناليزير_اناليز": "tableau_parser.parser.TableauWorkbookAnalyzer.analyze",
    "تابليو_بارسير_بارسير_تابليو_وركبوك_اناليسيس": "tableau_parser.parser.TableauWorkbookAnalysis",
    "تابليو_بارسير_بارسير_تابليو_وركبوك_ريسبونس": "tableau_parser.parser.TableauWorkbookResponse",
    "تابليو_بارسير_بارسير_داتاساورك_معلومات": "tableau_parser.parser.DatasourceInfo",
    "تابليو_بارسير_بارسير_ديتيلس": "tableau_parser.parser.Details",
    "تابليو_بارسير_بارسير_ديتيلس_بارسير": "tableau_parser.parser.DetailsParser",
    "تابليو_بارسير_بارسير_ديتيلس_بارسير_بارس": "tableau_parser.parser.DetailsParser.parse",
    "تابليو_بارسير_بارسير_سوماري": "tableau_parser.parser.Summary",
    "تابليو_بارسير_بارسير_سوماري_بارسير": "tableau_parser.parser.SummaryParser",
    "تابليو_بارسير_بارسير_سوماري_بارسير_بارس": "tableau_parser.parser.SummaryParser.parse",
    "تابليو_بارسير_بارسير_شيت": "tableau_parser.parser.Sheet",
    "تابليو_بارسير_بارسير_كالكولاتيون": "tableau_parser.parser.Calculation",
    "تابليو_بارسير_بارسير_ملف_نوت_فاوند_خطأ": "tableau_parser.parser.FileNotFoundError",
    "تابليو_بارسير_بارسير_ينفاليد_ملف_خطأ": "tableau_parser.parser.InvalidFileError",
}

TABLEAU_PARSER_CONSTS = {
}

IMPORT_MODULES = ['tableau_parser', 'tableau_parser.parser']
IMPORT_CHECK = r"(?<![\w.])(?:tableau_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABLEAU_PARSER_HELP = [
    "# tableau_parser - مكتبة tableau_parser للغة APL",
]

_TABLEAU_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tableau_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABLEAU_PARSER_CONSTS:
        return TABLEAU_PARSER_CONSTS[word]
    if word in TABLEAU_PARSER_FUNCS:
        return TABLEAU_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABLEAU_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABLEAU_PARSER_TOKEN.sub(_tableau_parser_replace, text)
