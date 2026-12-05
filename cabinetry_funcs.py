"""مولّد تلقائياً — مكتبة cabinetry لـ APL.

مكتبة cabinetry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cabinetry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CABINETRY_FUNCS = {
    "كابينيتري_تيمبلاتيس_بوستبروسيس": "cabinetry.templates.postprocess",
    "كابينيتري_تيمبلاتيس_بوستبروسيسور_ابلي_بوستبروسيسينج": "cabinetry.templates.postprocessor.apply_postprocessing",
    "كابينيتري_تيمبلاتيس_بويلد": "cabinetry.templates.build",
    "كابينيتري_تيمبلاتيس_كوليكت": "cabinetry.templates.collect",
    "كابينيتري_جدولة_يلدس": "cabinetry.tabulate.yields",
    "كابينيتري_راوت_ابلي_إلى_كل_تيمبلاتيس": "cabinetry.route.apply_to_all_templates",
    "كابينيتري_راوت_راوتير": "cabinetry.route.Router",
    "كابينيتري_راوت_راوتير_ريجيستير_تيمبلات_بويلدير": "cabinetry.route.Router.register_template_builder",
    "كابينيتري_سموث_سموث_353_قه_تويك": "cabinetry.smooth.smooth_353qh_twice",
    "كابينيتري_ضبط_تسجيل": "cabinetry.set_logging",
    "كابينيتري_فيت_برينت_ريسولتس": "cabinetry.fit.print_results",
    "كابينيتري_فيت_حد": "cabinetry.fit.limit",
    "كابينيتري_فيت_رانكينج": "cabinetry.fit.ranking",
    "كابينيتري_فيت_ريسولتس_كونتينيرس_حد_ريسولتس": "cabinetry.fit.results_containers.LimitResults",
    "كابينيتري_فيت_ريسولتس_كونتينيرس_رانكينج_ريسولتس": "cabinetry.fit.results_containers.RankingResults",
    "كابينيتري_فيت_ريسولتس_كونتينيرس_سكان_ريسولتس": "cabinetry.fit.results_containers.ScanResults",
    "كابينيتري_فيت_ريسولتس_كونتينيرس_سيجنيفيكانك_ريسولتس": "cabinetry.fit.results_containers.SignificanceResults",
    "كابينيتري_فيت_ريسولتس_كونتينيرس_فيت_ريسولتس": "cabinetry.fit.results_containers.FitResults",
    "كابينيتري_فيت_سكان": "cabinetry.fit.scan",
    "كابينيتري_فيت_سيجنيفيكانك": "cabinetry.fit.significance",
    "كابينيتري_فيت_فيت": "cabinetry.fit.fit",
    "كابينيتري_فيسواليز_بلوت_موديل_بيانات_مك": "cabinetry.visualize.plot_model.data_mc",
    "كابينيتري_فيسواليز_بلوت_موديل_تيمبلاتيس": "cabinetry.visualize.plot_model.templates",
    "كابينيتري_فيسواليز_بلوت_موديل_موديفير_جريد": "cabinetry.visualize.plot_model.modifier_grid",
    "كابينيتري_فيسواليز_بلوت_نتيجة_بولس": "cabinetry.visualize.plot_result.pulls",
    "كابينيتري_فيسواليز_بلوت_نتيجة_حد": "cabinetry.visualize.plot_result.limit",
    "كابينيتري_فيسواليز_بلوت_نتيجة_رانكينج": "cabinetry.visualize.plot_result.ranking",
    "كابينيتري_فيسواليز_بلوت_نتيجة_سكان": "cabinetry.visualize.plot_result.scan",
    "كابينيتري_فيسواليز_بلوت_نتيجة_كوريلاتيون_ماتريكس": "cabinetry.visualize.plot_result.correlation_matrix",
    "كابينيتري_فيسواليز_بولس": "cabinetry.visualize.pulls",
    "كابينيتري_فيسواليز_بيانات_مك": "cabinetry.visualize.data_mc",
    "كابينيتري_فيسواليز_بيانات_مك_فروم_هيستوجرامس": "cabinetry.visualize.data_mc_from_histograms",
    "كابينيتري_فيسواليز_تيمبلاتيس": "cabinetry.visualize.templates",
    "كابينيتري_فيسواليز_حد": "cabinetry.visualize.limit",
    "كابينيتري_فيسواليز_رانكينج": "cabinetry.visualize.ranking",
    "كابينيتري_فيسواليز_سكان": "cabinetry.visualize.scan",
    "كابينيتري_فيسواليز_كوريلاتيون_ماتريكس": "cabinetry.visualize.correlation_matrix",
    "كابينيتري_فيسواليز_موديفير_جريد": "cabinetry.visualize.modifier_grid",
    "كابينيتري_كلي_ورديريد_جمّع": "cabinetry.cli.OrderedGroup",
    "كابينيتري_كلي_ورديريد_جمّع_قائمة_كوماندس": "cabinetry.cli.OrderedGroup.list_commands",
    "كابينيتري_كونتريب_هيستوجرام_ريدير_ويث_وبروت": "cabinetry.contrib.histogram_reader.with_uproot",
    "كابينيتري_كونتريب_هيستوجرام_كريتور_ويث_وبروت": "cabinetry.contrib.histogram_creator.with_uproot",
    "كابينيتري_كونفيجوراتيون_برينت_وفيرفيو": "cabinetry.configuration.print_overview",
    "كابينيتري_كونفيجوراتيون_حمّل": "cabinetry.configuration.load",
    "كابينيتري_كونفيجوراتيون_ريجيون_قاموس": "cabinetry.configuration.region_dict",
    "كابينيتري_كونفيجوراتيون_ريجيون_يحتوي_عينة": "cabinetry.configuration.region_contains_sample",
    "كابينيتري_كونفيجوراتيون_ريجيون_يحتوي_موديفير": "cabinetry.configuration.region_contains_modifier",
    "كابينيتري_كونفيجوراتيون_عينة_يحتوي_موديفير": "cabinetry.configuration.sample_contains_modifier",
    "كابينيتري_كونفيجوراتيون_فاليدات": "cabinetry.configuration.validate",
    "كابينيتري_كونفيجوراتيون_هيستوجرام_هل_نيديد": "cabinetry.configuration.histogram_is_needed",
    "كابينيتري_موديل_وتيلس_اسيموف_باراميتيرس": "cabinetry.model_utils.asimov_parameters",
    "كابينيتري_موديل_وتيلس_اسيموف_بيانات": "cabinetry.model_utils.asimov_data",
    "كابينيتري_موديل_وتيلس_بريديكتيون": "cabinetry.model_utils.prediction",
    "كابينيتري_موديل_وتيلس_بريفيت_ونسيرتينتيس": "cabinetry.model_utils.prefit_uncertainties",
    "كابينيتري_موديل_وتيلس_طابق_فيت_ريسولتس": "cabinetry.model_utils.match_fit_results",
    "كابينيتري_موديل_وتيلس_موديل_اند_بيانات": "cabinetry.model_utils.model_and_data",
    "كابينيتري_موديل_وتيلس_موديل_بريديكتيون": "cabinetry.model_utils.ModelPrediction",
    "كابينيتري_موديل_وتيلس_ونكونسترينيد_باراميتير_عدد": "cabinetry.model_utils.unconstrained_parameter_count",
    "كابينيتري_موديل_وتيلس_يلد_ستديف": "cabinetry.model_utils.yield_stdev",
    "كابينيتري_هيستو_اسم": "cabinetry.histo.name",
    "كابينيتري_هيستو_هيستوجرام": "cabinetry.histo.Histogram",
    "كابينيتري_هيستو_هيستوجرام_ساف": "cabinetry.histo.Histogram.save",
    "كابينيتري_هيستو_هيستوجرام_فاليدات": "cabinetry.histo.Histogram.validate",
    "كابينيتري_هيستو_هيستوجرام_فروم_إعداد": "cabinetry.histo.Histogram.from_config",
    "كابينيتري_هيستو_هيستوجرام_فروم_اريس": "cabinetry.histo.Histogram.from_arrays",
    "كابينيتري_هيستو_هيستوجرام_فروم_مسار": "cabinetry.histo.Histogram.from_path",
    "كابينيتري_هيستو_هيستوجرام_نورماليز_إلى_يلد": "cabinetry.histo.Histogram.normalize_to_yield",
    "كابينيتري_وركسباك_بويلد": "cabinetry.workspace.build",
    "كابينيتري_وركسباك_حمّل": "cabinetry.workspace.load",
    "كابينيتري_وركسباك_ساف": "cabinetry.workspace.save",
    "كابينيتري_وركسباك_فاليدات": "cabinetry.workspace.validate",
    "كابينيتري_وركسباك_وركسباك_بويلدير": "cabinetry.workspace.WorkspaceBuilder",
    "كابينيتري_وركسباك_وركسباك_بويلدير_بويلد": "cabinetry.workspace.WorkspaceBuilder.build",
    "كابينيتري_وركسباك_وركسباك_بويلدير_تشانيلس": "cabinetry.workspace.WorkspaceBuilder.channels",
    "كابينيتري_وركسباك_وركسباك_بويلدير_سيس_موديفيرس": "cabinetry.workspace.WorkspaceBuilder.sys_modifiers",
    "كابينيتري_وركسباك_وركسباك_بويلدير_ميسوريمينتس": "cabinetry.workspace.WorkspaceBuilder.measurements",
    "كابينيتري_وركسباك_وركسباك_بويلدير_نورماليزاتيون_موديفير": "cabinetry.workspace.WorkspaceBuilder.normalization_modifier",
    "كابينيتري_وركسباك_وركسباك_بويلدير_نورمبلوسشاب_موديفيرس": "cabinetry.workspace.WorkspaceBuilder.normplusshape_modifiers",
    "كابينيتري_وركسباك_وركسباك_بويلدير_نورمفاكتور_موديفيرس": "cabinetry.workspace.WorkspaceBuilder.normfactor_modifiers",
    "كابينيتري_وركسباك_وركسباك_بويلدير_وبسيرفاتيونس": "cabinetry.workspace.WorkspaceBuilder.observations",
}

CABINETRY_CONSTS = {
    "كابينيتري_فيسواليز_بلوت_موديل_MPL_STYLE": "cabinetry.visualize.plot_model.MPL_STYLE",
    "كابينيتري_فيسواليز_بلوت_نتيجة_MPL_GEQ_36": "cabinetry.visualize.plot_result.MPL_GEQ_36",
    "كابينيتري_فيسواليز_بلوت_نتيجة_MPL_STYLE": "cabinetry.visualize.plot_result.MPL_STYLE",
}

IMPORT_MODULES = ['cabinetry', 'cabinetry.cli', 'cabinetry.configuration', 'cabinetry.contrib.histogram_creator', 'cabinetry.contrib.histogram_reader', 'cabinetry.fit', 'cabinetry.fit.results_containers', 'cabinetry.histo', 'cabinetry.model_utils', 'cabinetry.route', 'cabinetry.smooth', 'cabinetry.tabulate', 'cabinetry.templates', 'cabinetry.templates.postprocessor', 'cabinetry.visualize', 'cabinetry.visualize.plot_model', 'cabinetry.visualize.plot_result', 'cabinetry.workspace']
IMPORT_CHECK = r"(?<![\w.])(?:cabinetry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CABINETRY_HELP = [
    "# cabinetry - مكتبة cabinetry للغة APL",
]

_CABINETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cabinetry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CABINETRY_CONSTS:
        return CABINETRY_CONSTS[word]
    if word in CABINETRY_FUNCS:
        return CABINETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CABINETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CABINETRY_TOKEN.sub(_cabinetry_replace, text)
