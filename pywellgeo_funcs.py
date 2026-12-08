"""مولّد تلقائياً — مكتبة pywellgeo لـ APL.

مكتبة pywellgeo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywellgeo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWELLGEO_FUNCS = {
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب": "pywellgeo.transformations.azim_dip.AzimDip",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_ازيمديب_2_فيكتور": "pywellgeo.transformations.azim_dip.AzimDip.azimdip2Vector",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_ازيمديب_2_نورمال": "pywellgeo.transformations.azim_dip.AzimDip.azimdip2normal",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_انسخ": "pywellgeo.transformations.azim_dip.AzimDip.copy",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_بلان_2_نورمال": "pywellgeo.transformations.azim_dip.AzimDip.plane2normal",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_بلان_2_نورمال_ريف": "pywellgeo.transformations.azim_dip.AzimDip.plane2normal_ref",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_تيست": "pywellgeo.transformations.azim_dip.AzimDip.test",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_سوابسيجن": "pywellgeo.transformations.azim_dip.AzimDip.swapsign",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_سوابنورمال": "pywellgeo.transformations.azim_dip.AzimDip.swapnormal",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_فروم_فيكتور": "pywellgeo.transformations.azim_dip.AzimDip.from_vector",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_نورماليز_فيكتور": "pywellgeo.transformations.azim_dip.AzimDip.normalize_vector",
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_تشيك_تيني": "pywellgeo.transformations.azim_dip.checkTiny",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_بلان_بيتش_فروم_فيكتورس": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.plane_pitch_from_vectors",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_بلانيس_ينتيرسيكت": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.planes_intersect",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_جلوبال": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2global",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_جلوبال_ورينتاتيون": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2global_orientation",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_لوكال": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2local",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_لوكال_ورينتاتيون": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2local_orientation",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_تيست": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.test",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_روتز": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.rotz",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_روتكس": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.rotx",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_روتي": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.roty",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_سطر_بلان_ينتيرسيكت": "pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.line_plane_intersect",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_اقرأ_ينبوت": "pywellgeo.well_data.dc1dwell.read_input",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_جد_كود_بيناري_سيرتش": "pywellgeo.well_data.dc1dwell.find_kod_binary_search",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل": "pywellgeo.well_data.dc1dwell.Dc1dwell",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_برودوكتيفيتي": "pywellgeo.well_data.dc1dwell.Dc1dwell.productivity",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_تبرودوكتيون": "pywellgeo.well_data.dc1dwell.Dc1dwell.tproduction",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_جلب_بارامس": "pywellgeo.well_data.dc1dwell.Dc1dwell.get_params",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_جلب_بسيودو_كوب": "pywellgeo.well_data.dc1dwell.Dc1dwell.getPseudoKop",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_حدّث_بارامس": "pywellgeo.well_data.dc1dwell.Dc1dwell.update_params",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_حدّث_ريستيمب": "pywellgeo.well_data.dc1dwell.Dc1dwell.update_restemp",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_دب_سيفون": "pywellgeo.well_data.dc1dwell.Dc1dwell.dp_syphon",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_دب_فريكتيون": "pywellgeo.well_data.dc1dwell.Dc1dwell.dp_friction",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_فروم_كونفيجفيل": "pywellgeo.well_data.dc1dwell.Dc1dwell.from_configfile",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_كالكولات_DP": "pywellgeo.well_data.dc1dwell.Dc1dwell.calculateDP",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_كالكولات_DP_قفول": "pywellgeo.well_data.dc1dwell.Dc1dwell.calculateDP_qvol",
    "بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_كالكولات_قفول": "pywellgeo.well_data.dc1dwell.Dc1dwell.calculateQvol",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس": "pywellgeo.well_data.names_constants.Constants",
    "بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_جلب_ويل_بريس": "pywellgeo.well_data.water_properties.getWellPres",
    "بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_دينسيتي": "pywellgeo.well_data.water_properties.density",
    "بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_فيسكوسيتي": "pywellgeo.well_data.water_properties.viscosity",
    "بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_فيسكوسيتي_كيستين": "pywellgeo.well_data.water_properties.viscosityKestin",
    "بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_هيتكاباسيتي": "pywellgeo.well_data.water_properties.heatcapacity",
}

PYWELLGEO_CONSTS = {
    "بيويلجيو_ترانسفورماتيونس_ازيم_ديب_TINY": "pywellgeo.transformations.azim_dip.TINY",
    "بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_TINY": "pywellgeo.transformations.coordinate_transformation.TINY",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_BAR_SI": "pywellgeo.well_data.names_constants.Constants.BAR_SI",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_DARCY": "pywellgeo.well_data.names_constants.Constants.DARCY",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_INCH_SI": "pywellgeo.well_data.names_constants.Constants.INCH_SI",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_SI_BAR": "pywellgeo.well_data.names_constants.Constants.SI_BAR",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_SI_INCH": "pywellgeo.well_data.names_constants.Constants.SI_INCH",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_مينويلبور": "pywellgeo.well_data.names_constants.Constants.MAINWELLBORE",
    "بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_ويلتري": "pywellgeo.well_data.names_constants.Constants.WELLTREE",
}

IMPORT_MODULES = ['pywellgeo', 'pywellgeo.transformations.azim_dip', 'pywellgeo.transformations.coordinate_transformation', 'pywellgeo.well_data.dc1dwell', 'pywellgeo.well_data.names_constants', 'pywellgeo.well_data.water_properties']
IMPORT_CHECK = r"(?<![\w.])(?:pywellgeo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWELLGEO_HELP = [
    "# pywellgeo - مكتبة pywellgeo للغة APL",
]

_PYWELLGEO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywellgeo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWELLGEO_CONSTS:
        return PYWELLGEO_CONSTS[word]
    if word in PYWELLGEO_FUNCS:
        return PYWELLGEO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWELLGEO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWELLGEO_TOKEN.sub(_pywellgeo_replace, text)
