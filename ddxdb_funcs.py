"""مولّد تلقائياً — مكتبة ddxdb لـ APL.

مكتبة ddxdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ddxdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DDXDB_FUNCS = {
    "مكتبة_اد_اوتبوتس": "ddxdb.ad.Outputs",
    "مكتبة_اد_بريبار": "ddxdb.ad.prepare",
    "مكتبة_اد_بيانات_فوسيون_باكيند": "ddxdb.ad.DataFusionBackend",
    "مكتبة_اد_بيانات_فوسيون_باكيند_أسقط_تابل": "ddxdb.ad.DataFusionBackend.drop_table",
    "مكتبة_اد_بيانات_فوسيون_باكيند_بلان_سقل": "ddxdb.ad.DataFusionBackend.plan_sql",
    "مكتبة_اد_بيانات_فوسيون_باكيند_بلان_مفتاح": "ddxdb.ad.DataFusionBackend.plan_key",
    "مكتبة_اد_بيانات_فوسيون_باكيند_ريتورنس_روس": "ddxdb.ad.DataFusionBackend.returns_rows",
    "مكتبة_اد_بيانات_فوسيون_باكيند_ريتورنس_روس_كومبيليد": "ddxdb.ad.DataFusionBackend.returns_rows_compiled",
    "مكتبة_اد_بيانات_فوسيون_باكيند_سيسيون_مفتاح": "ddxdb.ad.DataFusionBackend.session_key",
    "مكتبة_اد_بيانات_فوسيون_باكيند_سيليكت_كل": "ddxdb.ad.DataFusionBackend.select_all",
    "مكتبة_اد_بيانات_فوسيون_باكيند_عرض_سقل": "ddxdb.ad.DataFusionBackend.view_sql",
    "مكتبة_اد_بيانات_فوسيون_باكيند_كومبيل": "ddxdb.ad.DataFusionBackend.compile",
    "مكتبة_اد_بيانات_فوسيون_باكيند_ماتيرياليز": "ddxdb.ad.DataFusionBackend.materialize",
    "مكتبة_اد_بيانات_فوسيون_باكيند_ماتيرياليز_كومبيليد": "ddxdb.ad.DataFusionBackend.materialize_compiled",
    "مكتبة_اد_جراد": "ddxdb.ad.grad",
    "مكتبة_اد_جفب": "ddxdb.ad.jvp",
    "مكتبة_اد_داتافرام": "ddxdb.ad.dataframe",
    "مكتبة_اد_ريجيستير_إيقاف_جرادينت": "ddxdb.ad.register_stop_gradient",
    "مكتبة_اد_سقل": "ddxdb.ad.sql",
    "مكتبة_اد_سقل_كل": "ddxdb.ad.sql_all",
    "مكتبة_اد_شغّل": "ddxdb.ad.run",
    "مكتبة_اد_فجب": "ddxdb.ad.vjp",
    "مكتبة_اوتبوت_تابل": "ddxdb.OutputTable",
    "مكتبة_اوتبوت_تابل_كويري": "ddxdb.OutputTable.query",
    "مكتبة_باكوارد_بروجرام": "ddxdb.BackwardProgram",
    "مكتبة_باكوارد_بروجرام_ستيبس": "ddxdb.BackwardProgram.steps",
    "مكتبة_باكوارد_بروجرام_ينتيرميديات_ستيبس": "ddxdb.BackwardProgram.intermediate_steps",
    "مكتبة_باكيند": "ddxdb.Backend",
    "مكتبة_باكيند_أسقط_تابل": "ddxdb.Backend.drop_table",
    "مكتبة_باكيند_بلان_سقل": "ddxdb.Backend.plan_sql",
    "مكتبة_باكيند_بلان_مفتاح": "ddxdb.Backend.plan_key",
    "مكتبة_باكيند_ريتورنس_روس": "ddxdb.Backend.returns_rows",
    "مكتبة_باكيند_ريتورنس_روس_كومبيليد": "ddxdb.Backend.returns_rows_compiled",
    "مكتبة_باكيند_سيسيون_مفتاح": "ddxdb.Backend.session_key",
    "مكتبة_باكيند_سيليكت_كل": "ddxdb.Backend.select_all",
    "مكتبة_باكيند_عرض_سقل": "ddxdb.Backend.view_sql",
    "مكتبة_باكيند_كومبيل": "ddxdb.Backend.compile",
    "مكتبة_باكيند_ماتيرياليز": "ddxdb.Backend.materialize",
    "مكتبة_باكيند_ماتيرياليز_كومبيليد": "ddxdb.Backend.materialize_compiled",
    "مكتبة_بروجرامس": "ddxdb.Programs",
    "مكتبة_بريبار": "ddxdb.prepare",
    "مكتبة_بريباريد": "ddxdb.Prepared",
    "مكتبة_بريباريد_شغّل": "ddxdb.Prepared.run",
    "مكتبة_تانجينت": "ddxdb.Tangent",
    "مكتبة_تشيك": "ddxdb.Check",
    "مكتبة_داتافوسيون_كونتيكست": "ddxdb.datafusion.Context",
    "مكتبة_داتافوسيون_كونتيكست_سقل": "ddxdb.datafusion.Context.sql",
    "مكتبة_دوكدب_إنشاء_فونكتيون": "ddxdb.duckdb.create_function",
    "مكتبة_دوكدب_بريبار": "ddxdb.duckdb.prepare",
    "مكتبة_دوكدب_دوك_DB_باكيند": "ddxdb.duckdb.DuckDBBackend",
    "مكتبة_دوكدب_دوك_DB_باكيند_أسقط_تابل": "ddxdb.duckdb.DuckDBBackend.drop_table",
    "مكتبة_دوكدب_دوك_DB_باكيند_بلان_سقل": "ddxdb.duckdb.DuckDBBackend.plan_sql",
    "مكتبة_دوكدب_دوك_DB_باكيند_بلان_مفتاح": "ddxdb.duckdb.DuckDBBackend.plan_key",
    "مكتبة_دوكدب_دوك_DB_باكيند_ريتورنس_روس": "ddxdb.duckdb.DuckDBBackend.returns_rows",
    "مكتبة_دوكدب_دوك_DB_باكيند_ريتورنس_روس_كومبيليد": "ddxdb.duckdb.DuckDBBackend.returns_rows_compiled",
    "مكتبة_دوكدب_دوك_DB_باكيند_سيسيون_مفتاح": "ddxdb.duckdb.DuckDBBackend.session_key",
    "مكتبة_دوكدب_دوك_DB_باكيند_سيليكت_كل": "ddxdb.duckdb.DuckDBBackend.select_all",
    "مكتبة_دوكدب_دوك_DB_باكيند_عرض_سقل": "ddxdb.duckdb.DuckDBBackend.view_sql",
    "مكتبة_دوكدب_دوك_DB_باكيند_كومبيل": "ddxdb.duckdb.DuckDBBackend.compile",
    "مكتبة_دوكدب_دوك_DB_باكيند_ماتيرياليز": "ddxdb.duckdb.DuckDBBackend.materialize",
    "مكتبة_دوكدب_دوك_DB_باكيند_ماتيرياليز_كومبيليد": "ddxdb.duckdb.DuckDBBackend.materialize_compiled",
    "مكتبة_دوكدب_سقل": "ddxdb.duckdb.sql",
    "مكتبة_دوكدب_سقل_كل": "ddxdb.duckdb.sql_all",
    "مكتبة_دوكدب_كورسور": "ddxdb.duckdb.cursor",
    "مكتبة_ريوريت": "ddxdb.rewrite",
    "مكتبة_ريوريتين": "ddxdb.Rewritten",
    "مكتبة_ريوريتين_ريليس": "ddxdb.Rewritten.release",
    "مكتبة_ستيب": "ddxdb.Step",
    "مكتبة_فوروارد_بروجرام": "ddxdb.ForwardProgram",
    "مكتبة_فوروارد_بروجرام_ستيبس": "ddxdb.ForwardProgram.steps",
    "مكتبة_ينبوت_تابل": "ddxdb.InputTable",
}

DDXDB_CONSTS = {
    "مكتبة_اد_STOP_جرادينت": "ddxdb.ad.STOP_GRADIENT",
    "مكتبة_دوكدب_STOP_جرادينت": "ddxdb.duckdb.STOP_GRADIENT",
}

IMPORT_MODULES = ['ddxdb', 'ddxdb.ad', 'ddxdb.datafusion', 'ddxdb.duckdb']
IMPORT_CHECK = r"(?<![\w.])(?:ddxdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DDXDB_HELP = [
    "# ddxdb - مكتبة ddxdb للغة APL",
]

_DDXDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ddxdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DDXDB_CONSTS:
        return DDXDB_CONSTS[word]
    if word in DDXDB_FUNCS:
        return DDXDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DDXDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DDXDB_TOKEN.sub(_ddxdb_replace, text)
