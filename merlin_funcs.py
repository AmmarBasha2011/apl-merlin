"""مولّد تلقائياً — مكتبة merlin لـ APL.

مكتبة merlin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية merlin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MERLIN_FUNCS = {
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك": "merlin.core.protocols.DataFrameLike",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_أسقط": "merlin.core.protocols.DataFrameLike.drop",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_أقصى": "merlin.core.protocols.DataFrameLike.max",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_إلى_قاموس": "merlin.core.protocols.DataFrameLike.to_dict",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_إلى_نومبي": "merlin.core.protocols.DataFrameLike.to_numpy",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ابلي": "merlin.core.protocols.DataFrameLike.apply",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_اربط": "merlin.core.protocols.DataFrameLike.join",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_بدّل": "merlin.core.protocols.DataFrameLike.transpose",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_بيب": "merlin.core.protocols.DataFrameLike.pipe",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_بيفوت": "merlin.core.protocols.DataFrameLike.pivot",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_جراوبي": "merlin.core.protocols.DataFrameLike.groupby",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ديسكريب": "merlin.core.protocols.DataFrameLike.describe",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ذيل": "merlin.core.protocols.DataFrameLike.tail",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_رأس": "merlin.core.protocols.DataFrameLike.head",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ريبلاك": "merlin.core.protocols.DataFrameLike.replace",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_رينام": "merlin.core.protocols.DataFrameLike.rename",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ستد": "merlin.core.protocols.DataFrameLike.std",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_شاب": "merlin.core.protocols.DataFrameLike.shape",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_شيفت": "merlin.core.protocols.DataFrameLike.shift",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ضرب": "merlin.core.protocols.DataFrameLike.product",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_عينة": "merlin.core.protocols.DataFrameLike.sample",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_فار": "merlin.core.protocols.DataFrameLike.var",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_كوانتيل": "merlin.core.protocols.DataFrameLike.quantile",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_متوسط": "merlin.core.protocols.DataFrameLike.mean",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_مجموع": "merlin.core.protocols.DataFrameLike.sum",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_وسيط": "merlin.core.protocols.DataFrameLike.median",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ونستاك": "merlin.core.protocols.DataFrameLike.unstack",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_يكسبلود": "merlin.core.protocols.DataFrameLike.explode",
    "مكتبة_كور_بروتوكولس_بيانات_فرام_ليك_ينتيربولات": "merlin.core.protocols.DataFrameLike.interpolate",
    "مكتبة_كور_بروتوكولس_ترانسفورمابل": "merlin.core.protocols.Transformable",
    "مكتبة_كور_بروتوكولس_ترانسفورمابل_دتيبيس": "merlin.core.protocols.Transformable.dtypes",
    "مكتبة_كور_بروتوكولس_ترانسفورمابل_كولومنس": "merlin.core.protocols.Transformable.columns",
    "مكتبة_كور_بروتوكولس_سيريس_ليك": "merlin.core.protocols.SeriesLike",
    "مكتبة_كور_بروتوكولس_سيريس_ليك_دتيب": "merlin.core.protocols.SeriesLike.dtype",
    "مكتبة_كور_بروتوكولس_سيريس_ليك_قيم": "merlin.core.protocols.SeriesLike.values",
    "مكتبة_كور_بروتوكولس_قاموس_ليك": "merlin.core.protocols.DictLike",
    "مكتبة_كور_بروتوكولس_قاموس_ليك_انسخ": "merlin.core.protocols.DictLike.copy",
    "مكتبة_كور_بروتوكولس_قاموس_ليك_حدّث": "merlin.core.protocols.DictLike.update",
    "مكتبة_كور_بروتوكولس_قاموس_ليك_عناصر": "merlin.core.protocols.DictLike.items",
    "مكتبة_كور_بروتوكولس_قاموس_ليك_قيم": "merlin.core.protocols.DictLike.values",
    "مكتبة_كور_بروتوكولس_قاموس_ليك_مفاتيح": "merlin.core.protocols.DictLike.keys",
}

MERLIN_CONSTS = {
    "مكتبة_كور_يملك_جبو_HAS_GPU": "merlin.core.has_gpu.HAS_GPU",
}

IMPORT_MODULES = ['merlin', 'merlin.core.has_gpu', 'merlin.core.protocols']
IMPORT_CHECK = r"(?<![\w.])(?:merlin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MERLIN_HELP = [
    "# merlin - مكتبة merlin للغة APL",
]

_MERLIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _merlin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MERLIN_CONSTS:
        return MERLIN_CONSTS[word]
    if word in MERLIN_FUNCS:
        return MERLIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MERLIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MERLIN_TOKEN.sub(_merlin_replace, text)
