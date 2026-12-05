"""مولّد تلقائياً — مكتبة stockstats لـ APL.

مكتبة stockstats للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stockstats، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STOCKSTATS_FUNCS = {
    "ستوكستاتس_دفت_كولومن": "stockstats.dft_column",
    "ستوكستاتس_دفت_نوافذ": "stockstats.dft_windows",
    "ستوكستاتس_ستوك_إحصاءات_خطأ": "stockstats.StockStatsError",
    "ستوكستاتس_ستوك_بيانات_فرام": "stockstats.StockDataFrame",
    "ستوكستاتس_ستوك_بيانات_فرام_أسقط_ذيل": "stockstats.StockDataFrame.drop_tail",
    "ستوكستاتس_ستوك_بيانات_فرام_أسقط_رأس": "stockstats.StockDataFrame.drop_head",
    "ستوكستاتس_ستوك_بيانات_فرام_أسقط_كولومن": "stockstats.StockDataFrame.drop_column",
    "ستوكستاتس_ستوك_بيانات_فرام_إلى_سيريس": "stockstats.StockDataFrame.to_series",
    "ستوكستاتس_ستوك_بيانات_فرام_إلى_صحيح": "stockstats.StockDataFrame.to_int",
    "ستوكستاتس_ستوك_بيانات_فرام_إلى_ينتس": "stockstats.StockDataFrame.to_ints",
    "ستوكستاتس_ستوك_بيانات_فرام_انسخ": "stockstats.StockDataFrame.copy",
    "ستوكستاتس_ستوك_بيانات_فرام_بارس_كروس_كولومن": "stockstats.StockDataFrame.parse_cross_column",
    "ستوكستاتس_ستوك_بيانات_فرام_بارس_كولومن_اسم": "stockstats.StockDataFrame.parse_column_name",
    "ستوكستاتس_ستوك_بيانات_فرام_بارس_كومبار_كولومن": "stockstats.StockDataFrame.parse_compare_column",
    "ستوكستاتس_ستوك_بيانات_فرام_بدء_فروم": "stockstats.StockDataFrame.start_from",
    "ستوكستاتس_ستوك_بيانات_فرام_تيل": "stockstats.StockDataFrame.till",
    "ستوكستاتس_ستوك_بيانات_فرام_جلب_صحيح_بوسيتيف": "stockstats.StockDataFrame.get_int_positive",
    "ستوكستاتس_ستوك_بيانات_فرام_روك": "stockstats.StockDataFrame.roc",
    "ستوكستاتس_ستوك_بيانات_فرام_ريتيب": "stockstats.StockDataFrame.retype",
    "ستوكستاتس_ستوك_بيانات_فرام_س_شيفت": "stockstats.StockDataFrame.s_shift",
    "ستوكستاتس_ستوك_بيانات_فرام_سل_تشانيل": "stockstats.StockDataFrame.ssl_channel",
    "ستوكستاتس_ستوك_بيانات_فرام_سما": "stockstats.StockDataFrame.sma",
    "ستوكستاتس_ستوك_بيانات_فرام_سما_2": "stockstats.StockDataFrame.smma",
    "ستوكستاتس_ستوك_بيانات_فرام_سيم_وما_4": "stockstats.StockDataFrame.sym_wma4",
    "ستوكستاتس_ستوك_بيانات_فرام_ضبط_نان": "stockstats.StockDataFrame.set_nan",
    "ستوكستاتس_ستوك_بيانات_فرام_كير": "stockstats.StockDataFrame.ker",
    "ستوكستاتس_ستوك_بيانات_فرام_لينير_ريج": "stockstats.StockDataFrame.linear_reg",
    "ستوكستاتس_ستوك_بيانات_فرام_لينير_وما": "stockstats.StockDataFrame.linear_wma",
    "ستوكستاتس_ستوك_بيانات_فرام_موف_أدنى": "stockstats.StockDataFrame.mov_min",
    "ستوكستاتس_ستوك_بيانات_فرام_موف_أقصى": "stockstats.StockDataFrame.mov_max",
    "ستوكستاتس_ستوك_بيانات_فرام_موف_ستد": "stockstats.StockDataFrame.mov_std",
    "ستوكستاتس_ستوك_بيانات_فرام_موف_فار": "stockstats.StockDataFrame.mov_var",
    "ستوكستاتس_ستوك_بيانات_فرام_موف_مجموع": "stockstats.StockDataFrame.mov_sum",
    "ستوكستاتس_ستوك_بيانات_فرام_هل_كروس_كولومنس": "stockstats.StockDataFrame.is_cross_columns",
    "ستوكستاتس_ستوك_بيانات_فرام_هل_كومبار_كولومنس": "stockstats.StockDataFrame.is_compare_columns",
    "ستوكستاتس_ستوك_بيانات_فرام_هما": "stockstats.StockDataFrame.hma",
    "ستوكستاتس_ستوك_بيانات_فرام_وبف": "stockstats.StockDataFrame.obv",
    "ستوكستاتس_ستوك_بيانات_فرام_وما": "stockstats.StockDataFrame.wma",
    "ستوكستاتس_ستوك_بيانات_فرام_ويثين": "stockstats.StockDataFrame.within",
    "ستوكستاتس_ستوك_بيانات_فرام_يما": "stockstats.StockDataFrame.ema",
    "ستوكستاتس_ستوك_بيانات_فرام_ينيت_كل": "stockstats.StockDataFrame.init_all",
    "ستوكستاتس_ضبط_دفت_نافذة": "stockstats.set_dft_window",
    "ستوكستاتس_وراب": "stockstats.wrap",
    "ستوكستاتس_ونوراب": "stockstats.unwrap",
}

STOCKSTATS_CONSTS = {
    "ستوكستاتس_ستوك_بيانات_فرام_ADXR_EMA": "stockstats.StockDataFrame.ADXR_EMA",
    "ستوكستاتس_ستوك_بيانات_فرام_ADX_EMA": "stockstats.StockDataFrame.ADX_EMA",
    "ستوكستاتس_ستوك_بيانات_فرام_BOLL_STD_TIMES": "stockstats.StockDataFrame.BOLL_STD_TIMES",
    "ستوكستاتس_ستوك_بيانات_فرام_CROSS_كولومن_MATCH_STR": "stockstats.StockDataFrame.CROSS_COLUMN_MATCH_STR",
    "ستوكستاتس_ستوك_بيانات_فرام_DX_SMMA": "stockstats.StockDataFrame.DX_SMMA",
    "ستوكستاتس_ستوك_بيانات_فرام_سوبيرتريند_MUL": "stockstats.StockDataFrame.SUPERTREND_MUL",
    "ستوكستاتس_ستوك_بيانات_فرام_كومبار_كولومن_MATCH_STR": "stockstats.StockDataFrame.COMPARE_COLUMN_MATCH_STR",
}

IMPORT_MODULES = ['stockstats']
IMPORT_CHECK = r"(?<![\w.])(?:stockstats)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STOCKSTATS_HELP = [
    "# stockstats - مكتبة stockstats للغة APL",
]

_STOCKSTATS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stockstats_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STOCKSTATS_CONSTS:
        return STOCKSTATS_CONSTS[word]
    if word in STOCKSTATS_FUNCS:
        return STOCKSTATS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STOCKSTATS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STOCKSTATS_TOKEN.sub(_stockstats_replace, text)
