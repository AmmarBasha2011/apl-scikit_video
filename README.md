Last updated: 2026-12-07

# مكتبة scikit_video للغة APL

مكتبة skvideo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `skvideo`.

## التثبيت

```
عمار مكتبة تحميل scikit_video
```

أو من داخل مشروعك:

```apl
استورد skvideo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `skvideo`، فلازم تكون متسطبة:

```
pip install scikit-video
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 81، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكفيديو_جلب_F_فمبيج_فيرسيون` | `skvideo.getFFmpegVersion` | دالة |
| `سكفيديو_جلب_F_فمبيج_مسار` | `skvideo.getFFmpegPath` | دالة |
| `سكفيديو_جلب_ليب_AV_فيرسيون` | `skvideo.getLibAVVersion` | دالة |
| `سكفيديو_جلب_ليب_AV_مسار` | `skvideo.getLibAVPath` | دالة |
| `سكفيديو_داتاسيتس_بيجبوكبوني` | `skvideo.datasets.bigbuckbunny` | دالة |
| `سكفيديو_داتاسيتس_بيكيس` | `skvideo.datasets.bikes` | دالة |
| `سكفيديو_داتاسيتس_فولريفيرينسيبير` | `skvideo.datasets.fullreferencepair` | دالة |
| `سكفيديو_سكان_فمبيج` | `skvideo.scan_ffmpeg` | دالة |
| `سكفيديو_سكان_ليباف` | `skvideo.scan_libav` | دالة |
| `سكفيديو_ضبط_F_فمبيج_مسار` | `skvideo.setFFmpegPath` | دالة |
| `سكفيديو_ضبط_ليب_AV_مسار` | `skvideo.setLibAVPath` | دالة |
| `سكفيديو_موتيون_بلوك_بلوك_كومب` | `skvideo.motion.block.blockComp` | دالة |
| `سكفيديو_موتيون_بلوك_بلوك_موتيون` | `skvideo.motion.block.blockMotion` | دالة |
| `سكفيديو_موتيون_جم_جلوبال_يدج_موتيون` | `skvideo.motion.gme.globalEdgeMotion` | دالة |
| `سكفيديو_ميسور_بريسكوي_بريسكوي_فيتوريس` | `skvideo.measure.brisque.brisque_features` | دالة |
| `سكفيديو_ميسور_سين_سينيديت` | `skvideo.measure.scene.scenedet` | دالة |
| `سكفيديو_ميسور_فيديو_جاوس_نافذة_فول` | `skvideo.measure.viideo.gauss_window_full` | دالة |
| `سكفيديو_ميسور_فيديو_فيديو_سكور` | `skvideo.measure.viideo.viideo_score` | دالة |
| `سكفيديو_ميسور_فيديو_فيديو_فيتوريس` | `skvideo.measure.viideo.viideo_features` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_NSS_سبيكترال_راتيوس_فيتور_يكستراكتيون` | `skvideo.measure.videobliinds.NSS_spectral_ratios_feature_extraction` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_تيمبورال_دك_فارياتيون_فيتور_يكستراكتيون` | `skvideo.measure.videobliinds.temporal_dc_variation_feature_extraction` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_فيديوبليندس_فيتوريس` | `skvideo.measure.videobliinds.videobliinds_features` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_كومبوت_نيق_فيتوريس` | `skvideo.measure.videobliinds.compute_niqe_features` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_كومبوتيكواليتي` | `skvideo.measure.videobliinds.computequality` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_موتيون_فيتور_يكستراكتيون` | `skvideo.measure.videobliinds.motion_feature_extraction` | دالة |
| `سكفيديو_ميسور_فيديوبليندس_يكستراكت_عند_باتشيس` | `skvideo.measure.videobliinds.extract_on_patches` | دالة |
| `سكفيديو_ميسور_لي_3_DDCT_لي_3_DDCT_فيتوريس` | `skvideo.measure.Li3DDCT.Li3DDCT_features` | دالة |
| `سكفيديو_ميسور_ماد_ماد` | `skvideo.measure.mad.mad` | دالة |
| `سكفيديو_وتيلس_أول` | `skvideo.utils.first` | دالة |
| `سكفيديو_وتيلس_إحصاءات_اجد_فيتوريس` | `skvideo.utils.stats.aggd_features` | دالة |
| `سكفيديو_وتيلس_إحصاءات_بيريد_ضرب` | `skvideo.utils.stats.paired_product` | دالة |
| `سكفيديو_وتيلس_إحصاءات_جد_فيتوريس` | `skvideo.utils.stats.ggd_features` | دالة |
| `سكفيديو_وتيلس_تشيك_اوتبوت` | `skvideo.utils.check_output` | دالة |
| `سكفيديو_وتيلس_تشيك_قاموس` | `skvideo.utils.check_dict` | دالة |
| `سكفيديو_وتيلس_تكرار_فريد` | `skvideo.utils.iter_unique` | دالة |
| `سكفيديو_وتيلس_رجب_2_جري` | `skvideo.utils.rgb2gray` | دالة |
| `سكفيديو_وتيلس_ستبير_حمّل_سب_5_فيلتيرس` | `skvideo.utils.stpyr.load_sp5filters` | دالة |
| `سكفيديو_وتيلس_ستبير_رولينج_نافذة` | `skvideo.utils.stpyr.rolling_window` | دالة |
| `سكفيديو_وتيلس_ستبير_رولينج_نافذة_لاستاكسيس` | `skvideo.utils.stpyr.rolling_window_lastaxis` | دالة |
| `سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد` | `skvideo.utils.stpyr.SpatialSteerablePyramid` | دالة |
| `سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_بويلد_ليفس` | `skvideo.utils.stpyr.SpatialSteerablePyramid.buildLevs` | دالة |
| `سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_ديكومبوس` | `skvideo.utils.stpyr.SpatialSteerablePyramid.decompose` | دالة |
| `سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_كور` | `skvideo.utils.stpyr.SpatialSteerablePyramid.corr` | دالة |
| `سكفيديو_وتيلس_ستبير_سباتيال_ستيرابل_بيراميد_يكستراكت_سينجل_باند` | `skvideo.utils.stpyr.SpatialSteerablePyramid.extractSingleBand` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل` | `skvideo.utils.stpyr.Steerable` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_أساس` | `skvideo.utils.stpyr.Steerable.base` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_بويلد_S_فبير` | `skvideo.utils.stpyr.Steerable.buildSFpyr` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_بويلد_S_فبيرليفس` | `skvideo.utils.stpyr.Steerable.buildSFpyrlevs` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_بوينت_وب` | `skvideo.utils.stpyr.Steerable.pointOp` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_ركوس_فن` | `skvideo.utils.stpyr.Steerable.rcosFn` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_ريكون_SF_بير_ليفس` | `skvideo.utils.stpyr.Steerable.reconSFPyrLevs` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_ريكون_S_فبير` | `skvideo.utils.stpyr.Steerable.reconSFpyr` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_ستير_انجل` | `skvideo.utils.stpyr.Steerable.steerAngle` | دالة |
| `سكفيديو_وتيلس_ستبير_ستيرابل_نورماليز` | `skvideo.utils.stpyr.Steerable.normalize` | دالة |
| `سكفيديو_وتيلس_ستبير_متوسط_كوف` | `skvideo.utils.stpyr.mean_cov` | دالة |
| `سكفيديو_وتيلس_فشاب` | `skvideo.utils.vshape` | دالة |
| `سكفيديو_وتيلس_كسملتوديكت_بارس` | `skvideo.utils.xmltodict.parse` | دالة |
| `سكفيديو_وتيلس_كسملتوديكت_بارسينج_ينتيروبتيد` | `skvideo.utils.xmltodict.ParsingInterrupted` | دالة |
| `سكفيديو_وتيلس_كسملتوديكت_ونبارس` | `skvideo.utils.xmltodict.unparse` | دالة |
| `سكفيديو_وتيلس_مسكن_جين_جاوس_نافذة` | `skvideo.utils.mscn.gen_gauss_window` | دالة |
| `سكفيديو_وتيلس_مسكن_كومبوت_يماج_مسكن_ترانسفورم` | `skvideo.utils.mscn.compute_image_mscn_transform` | دالة |
| `سكفيديو_وتيلس_وهير` | `skvideo.utils.where` | دالة |
| `سكفيديو_وتيلس_يدج_جاوس_نافذة` | `skvideo.utils.edge.gauss_window` | دالة |
| `سكفيديو_وتيلس_يدج_كاني` | `skvideo.utils.edge.canny` | دالة |
| `سكفيديو_وتيلس_يمابتشين` | `skvideo.utils.imapchain` | دالة |
| `سكفيديو_وتيلس_يوهير` | `skvideo.utils.iwhere` | دالة |
| `سكفيديو_وهيتش` | `skvideo.which` | دالة |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير` | `skvideo.io.avconv.LibAVReader` | دالة |
| `سكفيديو_يو_افكونف_ليب_AV_وريتير` | `skvideo.io.avconv.LibAVWriter` | دالة |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير` | `skvideo.io.ffmpeg.FFmpegReader` | دالة |
| `سكفيديو_يو_فمبيج_F_فمبيج_وريتير` | `skvideo.io.ffmpeg.FFmpegWriter` | دالة |
| `سكفيديو_يو_مجرد_فيديو_ريدير_مجرد` | `skvideo.io.abstract.VideoReaderAbstract` | دالة |
| `سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_أغلق` | `skvideo.io.abstract.VideoReaderAbstract.close` | دالة |
| `سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_التالي_فرام` | `skvideo.io.abstract.VideoReaderAbstract.nextFrame` | دالة |
| `سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_جلب_شاب` | `skvideo.io.abstract.VideoReaderAbstract.getShape` | دالة |
| `سكفيديو_يو_مجرد_فيديو_وريتير_مجرد` | `skvideo.io.abstract.VideoWriterAbstract` | دالة |
| `سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_أغلق` | `skvideo.io.abstract.VideoWriterAbstract.close` | دالة |
| `سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_اكتب_فرام` | `skvideo.io.abstract.VideoWriterAbstract.writeFrame` | دالة |
| `سكفيديو_يو_يو_فريد` | `skvideo.io.io.vread` | دالة |
| `سكفيديو_يو_يو_فريدير` | `skvideo.io.io.vreader` | دالة |
| `سكفيديو_يو_يو_فوريت` | `skvideo.io.io.vwrite` | دالة |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_NB_فراميس` | `skvideo.io.avconv.LibAVReader.INFO_NB_FRAMES` | ثابت |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_PIX_FMT` | `skvideo.io.avconv.LibAVReader.INFO_PIX_FMT` | ثابت |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_WIDTH` | `skvideo.io.avconv.LibAVReader.INFO_WIDTH` | ثابت |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_دوراتيون` | `skvideo.io.avconv.LibAVReader.INFO_DURATION` | ثابت |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_متوسط_فراميرات` | `skvideo.io.avconv.LibAVReader.INFO_AVERAGE_FRAMERATE` | ثابت |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_INFO_هيغت` | `skvideo.io.avconv.LibAVReader.INFO_HEIGHT` | ثابت |
| `سكفيديو_يو_افكونف_ليب_AV_ريدير_اوتبوت_ميثود` | `skvideo.io.avconv.LibAVReader.OUTPUT_METHOD` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_NB_فراميس` | `skvideo.io.ffmpeg.FFmpegReader.INFO_NB_FRAMES` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_PIX_FMT` | `skvideo.io.ffmpeg.FFmpegReader.INFO_PIX_FMT` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_WIDTH` | `skvideo.io.ffmpeg.FFmpegReader.INFO_WIDTH` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_دوراتيون` | `skvideo.io.ffmpeg.FFmpegReader.INFO_DURATION` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_متوسط_فراميرات` | `skvideo.io.ffmpeg.FFmpegReader.INFO_AVERAGE_FRAMERATE` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_INFO_هيغت` | `skvideo.io.ffmpeg.FFmpegReader.INFO_HEIGHT` | ثابت |
| `سكفيديو_يو_فمبيج_F_فمبيج_ريدير_اوتبوت_ميثود` | `skvideo.io.ffmpeg.FFmpegReader.OUTPUT_METHOD` | ثابت |
| `سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_افتراضي_INPUT_PIX_FMT` | `skvideo.io.abstract.VideoReaderAbstract.DEFAULT_INPUT_PIX_FMT` | ثابت |
| `سكفيديو_يو_مجرد_فيديو_ريدير_مجرد_افتراضي_فراميرات` | `skvideo.io.abstract.VideoReaderAbstract.DEFAULT_FRAMERATE` | ثابت |
| `سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_NEED_رجب2جري_HACK` | `skvideo.io.abstract.VideoWriterAbstract.NEED_RGB2GRAY_HACK` | ثابت |
| `سكفيديو_يو_مجرد_فيديو_وريتير_مجرد_افتراضي_اوتبوت_PIX_FMT` | `skvideo.io.abstract.VideoWriterAbstract.DEFAULT_OUTPUT_PIX_FMT` | ثابت |
