"""مولّد تلقائياً — مكتبة snapshottest لـ APL.

مكتبة snapshottest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snapshottest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNAPSHOTTEST_FUNCS = {
    "سنابشوتيست_بيتيست_بي_تيست_سنابشوت_تيست": "snapshottest.pytest.PyTestSnapshotTest",
    "سنابشوتيست_بيتيست_بيتيست_ادوبتيون": "snapshottest.pytest.pytest_addoption",
    "سنابشوتيست_بيتيست_بيتيست_اسيرتريبر_كومبار": "snapshottest.pytest.pytest_assertrepr_compare",
    "سنابشوتيست_بيتيست_بيتيست_تيرمينال_سوماري": "snapshottest.pytest.pytest_terminal_summary",
    "سنابشوتيست_بيتيست_بيتيست_كونفيجور": "snapshottest.pytest.pytest_configure",
    "سنابشوتيست_بيتيست_سنابشوت_سيسيون": "snapshottest.pytest.SnapshotSession",
    "سنابشوتيست_بيتيست_سنابشوت_سيسيون_ديسبلي": "snapshottest.pytest.SnapshotSession.display",
    "سنابشوتيست_جينيريك_ريبر_جينيريك_ريبر": "snapshottest.generic_repr.GenericRepr",
    "سنابشوتيست_جينيريك_ريبر_جينيريك_ريبر_فروم_قيمة": "snapshottest.generic_repr.GenericRepr.from_value",
    "سنابشوتيست_خطأ_سنابشوت_خطأ": "snapshottest.error.SnapshotError",
    "سنابشوتيست_خطأ_سنابشوت_نوت_فاوند": "snapshottest.error.SnapshotNotFound",
    "سنابشوتيست_دجانجو_تيست_رونير": "snapshottest.django.TestRunner",
    "سنابشوتيست_دجانجو_تيست_رونير_ميكسين": "snapshottest.django.TestRunnerMixin",
    "سنابشوتيست_دجانجو_تيست_رونير_ميكسين_أضف_ارجومينتس": "snapshottest.django.TestRunnerMixin.add_arguments",
    "سنابشوتيست_دجانجو_تيست_رونير_ميكسين_برينت_ريبورت": "snapshottest.django.TestRunnerMixin.print_report",
    "سنابشوتيست_دجانجو_تيست_رونير_ميكسين_شغّل_تيستس": "snapshottest.django.TestRunnerMixin.run_tests",
    "سنابشوتيست_دجانجو_تيست_كاس": "snapshottest.django.TestCase",
    "سنابشوتيست_دجانجو_سيمبل_تيست_كاس": "snapshottest.django.SimpleTestCase",
    "سنابشوتيست_ديف_بريتي_ديف": "snapshottest.diff.PrettyDiff",
    "سنابشوتيست_ديف_بريتي_ديف_جلب_ديف": "snapshottest.diff.PrettyDiff.get_diff",
    "سنابشوتيست_ديف_فورمات_سطر": "snapshottest.diff.format_line",
    "سنابشوتيست_ريبورتينج_ديف_ريبورت": "snapshottest.reporting.diff_report",
    "سنابشوتيست_ريبورتينج_ريبورتينج_أسطر": "snapshottest.reporting.reporting_lines",
    "سنابشوتيست_سنابشوت_سنابشوت": "snapshottest.snapshot.Snapshot",
    "سنابشوتيست_فورماتير_فورماتير": "snapshottest.formatter.Formatter",
    "سنابشوتيست_فورماتير_فورماتير_جلب_فورماتير": "snapshottest.formatter.Formatter.get_formatter",
    "سنابشوتيست_فورماتير_فورماتير_ريجيستير_فورماتير": "snapshottest.formatter.Formatter.register_formatter",
    "سنابشوتيست_فورماتير_فورماتير_فورمات": "snapshottest.formatter.Formatter.format",
    "سنابشوتيست_فورماتير_فورماتير_نورماليز": "snapshottest.formatter.Formatter.normalize",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير": "snapshottest.formatters.BaseFormatter",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير_اسيرت_قيمة_مطابقات_سنابشوت": "snapshottest.formatters.BaseFormatter.assert_value_matches_snapshot",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير_جلب_يمبورتس": "snapshottest.formatters.BaseFormatter.get_imports",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير_ستور": "snapshottest.formatters.BaseFormatter.store",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير_فورمات": "snapshottest.formatters.BaseFormatter.format",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير_كان_فورمات": "snapshottest.formatters.BaseFormatter.can_format",
    "سنابشوتيست_فورماتيرس_أساس_فورماتير_نورماليز": "snapshottest.formatters.BaseFormatter.normalize",
    "سنابشوتيست_فورماتيرس_افتراضي_فورماتيرس": "snapshottest.formatters.default_formatters",
    "سنابشوتيست_فورماتيرس_افتراضي_قاموس_فورماتير": "snapshottest.formatters.DefaultDictFormatter",
    "سنابشوتيست_فورماتيرس_افتراضي_قاموس_فورماتير_نورماليز": "snapshottest.formatters.DefaultDictFormatter.normalize",
    "سنابشوتيست_فورماتيرس_تريبر": "snapshottest.formatters.trepr",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير": "snapshottest.formatters.GenericFormatter",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير_اسيرت_قيمة_مطابقات_سنابشوت": "snapshottest.formatters.GenericFormatter.assert_value_matches_snapshot",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير_جلب_يمبورتس": "snapshottest.formatters.GenericFormatter.get_imports",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير_ستور": "snapshottest.formatters.GenericFormatter.store",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير_فورمات": "snapshottest.formatters.GenericFormatter.format",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير_كان_فورمات": "snapshottest.formatters.GenericFormatter.can_format",
    "سنابشوتيست_فورماتيرس_جينيريك_فورماتير_نورماليز": "snapshottest.formatters.GenericFormatter.normalize",
    "سنابشوتيست_فورماتيرس_فورمات_تسلسل": "snapshottest.formatters.format_sequence",
    "سنابشوتيست_فورماتيرس_فورمات_ستد_نوع": "snapshottest.formatters.format_std_type",
    "سنابشوتيست_فورماتيرس_فورمات_صف": "snapshottest.formatters.format_tuple",
    "سنابشوتيست_فورماتيرس_فورمات_ضبط": "snapshottest.formatters.format_set",
    "سنابشوتيست_فورماتيرس_فورمات_عشري": "snapshottest.formatters.format_float",
    "سنابشوتيست_فورماتيرس_فورمات_فروزينسيت": "snapshottest.formatters.format_frozenset",
    "سنابشوتيست_فورماتيرس_فورمات_قائمة": "snapshottest.formatters.format_list",
    "سنابشوتيست_فورماتيرس_فورمات_قاموس": "snapshottest.formatters.format_dict",
    "سنابشوتيست_فورماتيرس_فورمات_لاشيء": "snapshottest.formatters.format_none",
    "سنابشوتيست_فورماتيرس_فورمات_نص": "snapshottest.formatters.format_str",
    "سنابشوتيست_فورماتيرس_كوليكتيون_فورماتير": "snapshottest.formatters.CollectionFormatter",
    "سنابشوتيست_فورماتيرس_كوليكتيون_فورماتير_نورماليز": "snapshottest.formatters.CollectionFormatter.normalize",
    "سنابشوتيست_فورماتيرس_نوع_فورماتير": "snapshottest.formatters.TypeFormatter",
    "سنابشوتيست_فورماتيرس_نوع_فورماتير_فورمات": "snapshottest.formatters.TypeFormatter.format",
    "سنابشوتيست_فورماتيرس_نوع_فورماتير_كان_فورمات": "snapshottest.formatters.TypeFormatter.can_format",
    "سنابشوتيست_مرتب_قاموس_قاموس_مرتب": "snapshottest.sorted_dict.SortedDict",
    "سنابشوتيست_ملف_ملف_سنابشوت": "snapshottest.file.FileSnapshot",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير": "snapshottest.file.FileSnapshotFormatter",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير_اسيرت_قيمة_مطابقات_سنابشوت": "snapshottest.file.FileSnapshotFormatter.assert_value_matches_snapshot",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير_جلب_ملف_سنابشوت_دير": "snapshottest.file.FileSnapshotFormatter.get_file_snapshot_dir",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير_جلب_يمبورتس": "snapshottest.file.FileSnapshotFormatter.get_imports",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير_ستور": "snapshottest.file.FileSnapshotFormatter.store",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير_فورمات": "snapshottest.file.FileSnapshotFormatter.format",
    "سنابشوتيست_ملف_ملف_سنابشوت_فورماتير_كان_فورمات": "snapshottest.file.FileSnapshotFormatter.can_format",
    "سنابشوتيست_مودول_اسيرت_طابق_سنابشوت": "snapshottest.module.assert_match_snapshot",
    "سنابشوتيست_مودول_سنابشوت_تيست": "snapshottest.module.SnapshotTest",
    "سنابشوتيست_مودول_سنابشوت_تيست_اسيرت_طابق": "snapshottest.module.SnapshotTest.assert_match",
    "سنابشوتيست_مودول_سنابشوت_تيست_اسيرت_قيمة_مطابقات_سنابشوت": "snapshottest.module.SnapshotTest.assert_value_matches_snapshot",
    "سنابشوتيست_مودول_سنابشوت_تيست_اسيرت_يكوالس": "snapshottest.module.SnapshotTest.assert_equals",
    "سنابشوتيست_مودول_سنابشوت_تيست_ساف_تشانجيس": "snapshottest.module.SnapshotTest.save_changes",
    "سنابشوتيست_مودول_سنابشوت_تيست_ستور": "snapshottest.module.SnapshotTest.store",
    "سنابشوتيست_مودول_سنابشوت_تيست_فيسيت": "snapshottest.module.SnapshotTest.visit",
    "سنابشوتيست_مودول_سنابشوت_تيست_فيل": "snapshottest.module.SnapshotTest.fail",
    "سنابشوتيست_مودول_سنابشوت_مودول": "snapshottest.module.SnapshotModule",
    "سنابشوتيست_مودول_سنابشوت_مودول_إجمالي_ونفيسيتيد_سنابشوتس": "snapshottest.module.SnapshotModule.total_unvisited_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_إحصاءات_جديد_سنابشوتس": "snapshottest.module.SnapshotModule.stats_new_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_إحصاءات_سوكسيسفول_سنابشوتس": "snapshottest.module.SnapshotModule.stats_successful_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_إحصاءات_فور_مودول": "snapshottest.module.SnapshotModule.stats_for_module",
    "سنابشوتيست_مودول_سنابشوت_مودول_إحصاءات_فيسيتيد_سنابشوتس": "snapshottest.module.SnapshotModule.stats_visited_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_إحصاءات_فيليد_سنابشوتس": "snapshottest.module.SnapshotModule.stats_failed_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_إحصاءات_ونفيسيتيد_سنابشوتس": "snapshottest.module.SnapshotModule.stats_unvisited_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_احذف_ونفيسيتيد": "snapshottest.module.SnapshotModule.delete_unvisited",
    "سنابشوتيست_مودول_سنابشوت_مودول_جلب_مودول_فور_تيستباث": "snapshottest.module.SnapshotModule.get_module_for_testpath",
    "سنابشوتيست_مودول_سنابشوت_مودول_جلب_مودوليس": "snapshottest.module.SnapshotModule.get_modules",
    "سنابشوتيست_مودول_سنابشوت_مودول_حمّل_سنابشوتس": "snapshottest.module.SnapshotModule.load_snapshots",
    "سنابشوتيست_مودول_سنابشوت_مودول_ساف": "snapshottest.module.SnapshotModule.save",
    "سنابشوتيست_مودول_سنابشوت_مودول_فيسيت": "snapshottest.module.SnapshotModule.visit",
    "سنابشوتيست_مودول_سنابشوت_مودول_مارك_فيليد": "snapshottest.module.SnapshotModule.mark_failed",
    "سنابشوتيست_مودول_سنابشوت_مودول_يملك_سنابشوتس": "snapshottest.module.SnapshotModule.has_snapshots",
    "سنابشوتيست_ونيتيست_تيست_كاس": "snapshottest.unittest.TestCase",
    "سنابشوتيست_ونيتيست_تيست_كاس_اسيرت_طابق_سنابشوت": "snapshottest.unittest.TestCase.assertMatchSnapshot",
    "سنابشوتيست_ونيتيست_تيست_كاس_اسيرت_طابق_سنابشوت_2": "snapshottest.unittest.TestCase.assert_match_snapshot",
    "سنابشوتيست_ونيتيست_تيست_كاس_تير_دون": "snapshottest.unittest.TestCase.tearDown",
    "سنابشوتيست_ونيتيست_تيست_كاس_تير_دون_كلاس": "snapshottest.unittest.TestCase.tearDownClass",
    "سنابشوتيست_ونيتيست_تيست_كاس_ضبط_وب": "snapshottest.unittest.TestCase.setUp",
    "سنابشوتيست_ونيتيست_تيست_كاس_ضبط_وب_كلاس": "snapshottest.unittest.TestCase.setUpClass",
    "سنابشوتيست_ونيتيست_تيست_كاس_كومبار_بريتي_ديفس": "snapshottest.unittest.TestCase.comparePrettyDifs",
    "سنابشوتيست_ونيتيست_ونيت_تيست_سنابشوت_تيست": "snapshottest.unittest.UnitTestSnapshotTest",
    "سنابشوتيست_ونيتيست_ونيت_تيست_سنابشوت_تيست_اسيرت_يكوالس": "snapshottest.unittest.UnitTestSnapshotTest.assert_equals",
}

SNAPSHOTTEST_CONSTS = {
}

IMPORT_MODULES = ['snapshottest', 'snapshottest.diff', 'snapshottest.django', 'snapshottest.error', 'snapshottest.file', 'snapshottest.formatter', 'snapshottest.formatters', 'snapshottest.generic_repr', 'snapshottest.module', 'snapshottest.pytest', 'snapshottest.reporting', 'snapshottest.snapshot', 'snapshottest.sorted_dict', 'snapshottest.unittest']
IMPORT_CHECK = r"(?<![\w.])(?:snapshottest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNAPSHOTTEST_HELP = [
    "# snapshottest - مكتبة snapshottest للغة APL",
]

_SNAPSHOTTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snapshottest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNAPSHOTTEST_CONSTS:
        return SNAPSHOTTEST_CONSTS[word]
    if word in SNAPSHOTTEST_FUNCS:
        return SNAPSHOTTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNAPSHOTTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNAPSHOTTEST_TOKEN.sub(_snapshottest_replace, text)
