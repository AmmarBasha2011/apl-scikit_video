"""مولّد تلقائياً — مكتبة scikit_video لـ APL.

مكتبة skvideo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skvideo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIKIT_VIDEO_FUNCS = {
    "سكفيديو_جلب_F_فمبيج_فيرسيون": "skvideo.getFFmpegVersion",
    "سكفيديو_جلب_F_فمبيج_مسار": "skvideo.getFFmpegPath",
    "سكفيديو_جلب_ليب_AV_فيرسيون": "skvideo.getLibAVVersion",
    "سكفيديو_جلب_ليب_AV_مسار": "skvideo.getLibAVPath",
    "سكفيديو_داتاسيتس_بيجبوكبوني": "skvideo.datasets.bigbuckbunny",
    "سكفيديو_داتاسيتس_بيكيس": "skvideo.datasets.bikes",
    "سكفيديو_داتاسيتس_فولريفيرينسيبير": "skvideo.datasets.fullreferencepair",
    "سكفيديو_سكان_فمبيج": "skvideo.scan_ffmpeg",
    "سكفيديو_سكان_ليباف": "skvideo.scan_libav",
    "سكفيديو_ضبط_F_فمبيج_مسار": "skvideo.setFFmpegPath",
    "سكفيديو_ضبط_ليب_AV_مسار": "skvideo.setLibAVPath",
    "سكفيديو_موتيون_بلوك_بلوك_كومب": "skvideo.motion.block.blockComp",
    "سكفيديو_موتيون_بلوك_بلوك_موتيون": "skvideo.motion.block.blockMotion",
    "سكفيديو_موتيون_جم_جلوبال_يدج_موتيون": "skvideo.motion.gme.globalEdgeMotion",
    "سكفيديو_ميسور_بريسكوي_بريسكوي_فيتوريس": "skvideo.measure.brisque.brisque_features",
    "سكفيديو_ميسور_سين_سينيديت": "skvideo.measure.scene.scenedet",
    "سكفيديو_ميسور_فيديو_جاوس_نافذة_فول": "skvideo.measure.viideo.gauss_window_full",
    "سكفيديو_ميسور_فيديو_فيديو_سكور": "skvideo.measure.viideo.viideo_score",
    "سكفيديو_ميسور_فيديو_فيديو_فيتوريس": "skvideo.measure.viideo.viideo_features",
    "سكفيديو_ميسور_فيديوبليندس_NSS_سبيكترال_راتيوس_فيتور_يكستراكتيون": "skvideo.measure.videobliinds.NSS_spectral_ratios_feature_extraction",
    "سكفيديو_ميسور_فيديوبليندس_تيمبورال_دك_فارياتيون_فيتور_يكستراكتيون": "skvideo.measure.videobliinds.temporal_dc_variation_feature_extraction",
    "سكفيديو_ميسور_فيديوبليندس_فيديوبليندس_فيتوريس": "skvideo.measure.videobliinds.videobliinds_features",
    "سكفيديو_ميسور_فيديوبليندس_كومبوت_نيق_فيتوريس": "skvideo.measure.videobliinds.compute_niqe_features",
    "سكفيديو_ميسور_فيديوبليندس_كومبوتيكواليتي": "skvideo.measure.videobliinds.computequality",
    "سكفيديو_ميسور_فيديوبليندس_موتيون_فيتور_يكستراكتيون": "skvideo.measure.videobliinds.motion_feature_extraction",
    "سكفيديو_ميسور_فيديوبليندس_يكستراكت_عند_باتشيس": "skvideo.measure.videobliinds.extract_on_patches",
    "سكفيديو_ميسور_لي_3_DDCT_لي_3_DDCT_فيتوريس": "skvideo.measure.Li3DDCT.Li3DDCT_features",
    "سكفيديو_ميسور_ماد_ماد": "skvideo.measure.mad.mad",
    "سكفيديو_وتيلس_أول": "skvideo.utils.first",
    "سكفيديو_وتيلس_إحصاءات_اجد_فيتوريس": "skvideo.utils.stats.aggd_features",
    "سكفيديو_وتيلس_إحصاءات_بيريد_ضرب": "skvideo.utils.stats.paired_product",
    "سكفيديو_وتيلس_إحصاءات_جد_فيتوريس": "skvideo.utils.stats.ggd_features",
    "سكفيديو_وتيلس_تشيك_اوتبوت": "skvideo.utils.check_output",
    "سكفيديو_وتيلس_تشيك_قاموس": "skvideo.utils.check_dict",
    "سكفيديو_وتيلس_تكرار_فريد": "skvideo.utils.iter_unique",
    "سكفيديو_وتيلس_رجب_2_جري": "skvideo.utils.rgb2gray",
    "سكفيديو_وتيلس_ستبير_حمّل_سب_5_فيلتيرس": "skvideo.utils.stpyr.load_sp5filters",
    "سكفيديو_وتيلس_ستبير_رولينج_نافذة": "skvideo.utils.stpyr.rolling_window",
    "سكفيديو_وتيلس_ستبير_رولينج_نافذة_لاستاكسيس": "skvideo.utils.stpyr.rolling_window_lastaxis",
    "سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد": "skvideo.utils.stpyr.SpatialSteerablePyramid",
    "سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_بويلد_ليفس": "skvideo.utils.stpyr.SpatialSteerablePyramid.buildLevs",
    "سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_ديكومبوس": "skvideo.utils.stpyr.SpatialSteerablePyramid.decompose",
    "سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_كور": "skvideo.utils.stpyr.SpatialSteerablePyramid.corr",
    "سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_يكستراكت_سينجل_باند": "skvideo.utils.stpyr.SpatialSteerablePyramid.extractSingleBand",
    "سكفيديو_وتيلس_ستبير_ستيرابل": "skvideo.utils.stpyr.Steerable",
    "سكفيديو_وتيلس_ستبير_ستيرابل_أساس": "skvideo.utils.stpyr.Steerable.base",
    "سكفيديو_وتيلس_ستبير_ستيرابل_بويلد_S_فبير": "skvideo.utils.stpyr.Steerable.buildSFpyr",
    "سكفيديو_وتيلس_ستبير_ستيرابل_بويلد_S_فبيرليفس": "skvideo.utils.stpyr.Steerable.buildSFpyrlevs",
    "سكفيديو_وتيلس_ستبير_ستيرابل_بوينت_وب": "skvideo.utils.stpyr.Steerable.pointOp",
    "سكفيديو_وتيلس_ستبير_ستيرابل_ركوس_فن": "skvideo.utils.stpyr.Steerable.rcosFn",
    "سكفيديو_وتيلس_ستبير_ستيرابل_ريكون_SF_بير_ليفس": "skvideo.utils.stpyr.Steerable.reconSFPyrLevs",
    "سكفيديو_وتيلس_ستبير_ستيرابل_ريكون_S_فبير": "skvideo.utils.stpyr.Steerable.reconSFpyr",
    "سكفيديو_وتيلس_ستبير_ستيرابل_ستير_انجل": "skvideo.utils.stpyr.Steerable.steerAngle",
    "سكفيديو_وتيلس_ستبير_ستيرابل_نورماليز": "skvideo.utils.stpyr.Steerable.normalize",
    "سكفيديو_وتيلس_ستبير_متوسط_كوف": "skvideo.utils.stpyr.mean_cov",
    "سكفيديو_وتيلس_فشاب": "skvideo.utils.vshape",
    "سكفيديو_وتيلس_كسملتوديكت_بارس": "skvideo.utils.xmltodict.parse",
    "سكفيديو_وتيلس_كسملتوديكت_بارسينج_ينتيروبتيد": "skvideo.utils.xmltodict.ParsingInterrupted",
    "سكفيديو_وتيلس_كسملتوديكت_ونبارس": "skvideo.utils.xmltodict.unparse",
    "سكفيديو_وتيلس_مسكن_جين_جاوس_نافذة": "skvideo.utils.mscn.gen_gauss_window",
    "سكفيديو_وتيلس_مسكن_كومبوت_يماج_مسكن_ترانسفورم": "skvideo.utils.mscn.compute_image_mscn_transform",
    "سكفيديو_وتيلس_وهير": "skvideo.utils.where",
    "سكفيديو_وتيلس_يدج_جاوس_نافذة": "skvideo.utils.edge.gauss_window",
    "سكفيديو_وتيلس_يدج_كاني": "skvideo.utils.edge.canny",
    "سكفيديو_وتيلس_يمابتشين": "skvideo.utils.imapchain",
    "سكفيديو_وتيلس_يوهير": "skvideo.utils.iwhere",
    "سكفيديو_وهيتش": "skvideo.which",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير": "skvideo.io.avconv.LibAVReader",
    "سكفيديو_يو_افكونف_ليب_AV_وريتير": "skvideo.io.avconv.LibAVWriter",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير": "skvideo.io.ffmpeg.FFmpegReader",
    "سكفيديو_يو_فمبيج_F_فمبيج_وريتير": "skvideo.io.ffmpeg.FFmpegWriter",
    "سكفيديو_يو_مجرد_فيديو_ريدير_مجرد": "skvideo.io.abstract.VideoReaderAbstract",
    "سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_أغلق": "skvideo.io.abstract.VideoReaderAbstract.close",
    "سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_التالي_فرام": "skvideo.io.abstract.VideoReaderAbstract.nextFrame",
    "سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_جلب_شاب": "skvideo.io.abstract.VideoReaderAbstract.getShape",
    "سكفيديو_يو_مجرد_فيديو_وريتير_مجرد": "skvideo.io.abstract.VideoWriterAbstract",
    "سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_أغلق": "skvideo.io.abstract.VideoWriterAbstract.close",
    "سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_اكتب_فرام": "skvideo.io.abstract.VideoWriterAbstract.writeFrame",
    "سكفيديو_يو_يو_فريد": "skvideo.io.io.vread",
    "سكفيديو_يو_يو_فريدير": "skvideo.io.io.vreader",
    "سكفيديو_يو_يو_فوريت": "skvideo.io.io.vwrite",
}

SCIKIT_VIDEO_CONSTS = {
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_NB_فراميس": "skvideo.io.avconv.LibAVReader.INFO_NB_FRAMES",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_PIX_FMT": "skvideo.io.avconv.LibAVReader.INFO_PIX_FMT",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_WIDTH": "skvideo.io.avconv.LibAVReader.INFO_WIDTH",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_دوراتيون": "skvideo.io.avconv.LibAVReader.INFO_DURATION",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_متوسط_فراميرات": "skvideo.io.avconv.LibAVReader.INFO_AVERAGE_FRAMERATE",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_هيغت": "skvideo.io.avconv.LibAVReader.INFO_HEIGHT",
    "سكفيديو_يو_افكونف_ليب_AV_ريدير_اوتبوت_ميثود": "skvideo.io.avconv.LibAVReader.OUTPUT_METHOD",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_NB_فراميس": "skvideo.io.ffmpeg.FFmpegReader.INFO_NB_FRAMES",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_PIX_FMT": "skvideo.io.ffmpeg.FFmpegReader.INFO_PIX_FMT",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_WIDTH": "skvideo.io.ffmpeg.FFmpegReader.INFO_WIDTH",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_دوراتيون": "skvideo.io.ffmpeg.FFmpegReader.INFO_DURATION",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_متوسط_فراميرات": "skvideo.io.ffmpeg.FFmpegReader.INFO_AVERAGE_FRAMERATE",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_هيغت": "skvideo.io.ffmpeg.FFmpegReader.INFO_HEIGHT",
    "سكفيديو_يو_فمبيج_F_فمبيج_ريدير_اوتبوت_ميثود": "skvideo.io.ffmpeg.FFmpegReader.OUTPUT_METHOD",
    "سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_افتراضي_INPUT_PIX_FMT": "skvideo.io.abstract.VideoReaderAbstract.DEFAULT_INPUT_PIX_FMT",
    "سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_افتراضي_فراميرات": "skvideo.io.abstract.VideoReaderAbstract.DEFAULT_FRAMERATE",
    "سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_NEED_رجب2جري_HACK": "skvideo.io.abstract.VideoWriterAbstract.NEED_RGB2GRAY_HACK",
    "سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_افتراضي_اوتبوت_PIX_FMT": "skvideo.io.abstract.VideoWriterAbstract.DEFAULT_OUTPUT_PIX_FMT",
}

IMPORT_MODULES = ['skvideo', 'skvideo.datasets', 'skvideo.io.abstract', 'skvideo.io.avconv', 'skvideo.io.avprobe', 'skvideo.io.ffmpeg', 'skvideo.io.ffprobe', 'skvideo.io.io', 'skvideo.io.mprobe', 'skvideo.measure.Li3DDCT', 'skvideo.measure.brisque', 'skvideo.measure.mad', 'skvideo.measure.mae', 'skvideo.measure.mse', 'skvideo.measure.msssim', 'skvideo.measure.niqe', 'skvideo.measure.psnr', 'skvideo.measure.scene', 'skvideo.measure.ssim', 'skvideo.measure.strred', 'skvideo.measure.videobliinds', 'skvideo.measure.viideo', 'skvideo.motion.block', 'skvideo.motion.gme', 'skvideo.utils', 'skvideo.utils.edge', 'skvideo.utils.mscn', 'skvideo.utils.stats', 'skvideo.utils.stpyr', 'skvideo.utils.xmltodict']
IMPORT_CHECK = r"(?<![\w.])(?:skvideo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIKIT_VIDEO_HELP = [
    "# scikit_video - مكتبة skvideo للغة APL",
]

_SCIKIT_VIDEO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scikit_video_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIKIT_VIDEO_CONSTS:
        return SCIKIT_VIDEO_CONSTS[word]
    if word in SCIKIT_VIDEO_FUNCS:
        return SCIKIT_VIDEO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIKIT_VIDEO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIKIT_VIDEO_TOKEN.sub(_scikit_video_replace, text)
