"""مولّد تلقائياً — مكتبة pandas_ta_classic لـ APL.

مكتبة pandas_ta_classic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandas_ta_classic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDAS_TA_CLASSIC_FUNCS = {
    "بانداس_تا_كلاسيك_كاندليس_كدل_2_كروس_كدل_2_كروس": "pandas_ta_classic.candles.cdl_2crows.cdl_2crows",
    "بانداس_تا_كلاسيك_كاندليس_كدل_3_اوتسيد_كدل_3_اوتسيد": "pandas_ta_classic.candles.cdl_3outside.cdl_3outside",
    "بانداس_تا_كلاسيك_كاندليس_كدل_3_بلاكروس_كدل_3_بلاكروس": "pandas_ta_classic.candles.cdl_3blackcrows.cdl_3blackcrows",
    "بانداس_تا_كلاسيك_كاندليس_كدل_3_ستارسينساوث_كدل_3_ستارسينساوث": "pandas_ta_classic.candles.cdl_3starsinsouth.cdl_3starsinsouth",
    "بانداس_تا_كلاسيك_كاندليس_كدل_3_لينيستريك_كدل_3_لينيستريك": "pandas_ta_classic.candles.cdl_3linestrike.cdl_3linestrike",
    "بانداس_تا_كلاسيك_كاندليس_كدل_3_وهيتيسولديرس_كدل_3_وهيتيسولديرس": "pandas_ta_classic.candles.cdl_3whitesoldiers.cdl_3whitesoldiers",
    "بانداس_تا_كلاسيك_كاندليس_كدل_3_ينسيد_كدل_3_ينسيد": "pandas_ta_classic.candles.cdl_3inside.cdl_3inside",
    "بانداس_تا_كلاسيك_كاندليس_كدل_اباندونيدبابي_كدل_اباندونيدبابي": "pandas_ta_classic.candles.cdl_abandonedbaby.cdl_abandonedbaby",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ادفانسيبلوك_كدل_ادفانسيبلوك": "pandas_ta_classic.candles.cdl_advanceblock.cdl_advanceblock",
    "بانداس_تا_كلاسيك_كاندليس_كدل_بريكاوي_كدل_بريكاوي": "pandas_ta_classic.candles.cdl_breakaway.cdl_breakaway",
    "بانداس_تا_كلاسيك_كاندليس_كدل_بيرسينج_كدل_بيرسينج": "pandas_ta_classic.candles.cdl_piercing.cdl_piercing",
    "بانداس_تا_كلاسيك_كاندليس_كدل_بيلثولد_كدل_بيلثولد": "pandas_ta_classic.candles.cdl_belthold.cdl_belthold",
    "بانداس_تا_كلاسيك_كاندليس_كدل_تاسوكيجاب_كدل_تاسوكيجاب": "pandas_ta_classic.candles.cdl_tasukigap.cdl_tasukigap",
    "بانداس_تا_كلاسيك_كاندليس_كدل_تاكوري_كدل_تاكوري": "pandas_ta_classic.candles.cdl_takuri.cdl_takuri",
    "بانداس_تا_كلاسيك_كاندليس_كدل_تريستار_كدل_تريستار": "pandas_ta_classic.candles.cdl_tristar.cdl_tristar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ثروستينج_كدل_ثروستينج": "pandas_ta_classic.candles.cdl_thrusting.cdl_thrusting",
    "بانداس_تا_كلاسيك_كاندليس_كدل_جابسيديسيديوهيت_كدل_جابسيديسيديوهيت": "pandas_ta_classic.candles.cdl_gapsidesidewhite.cdl_gapsidesidewhite",
    "بانداس_تا_كلاسيك_كاندليس_كدل_جرافيستونيدوجي_كدل_جرافيستونيدوجي": "pandas_ta_classic.candles.cdl_gravestonedoji.cdl_gravestonedoji",
    "بانداس_تا_كلاسيك_كاندليس_كدل_داركلاودكوفير_كدل_داركلاودكوفير": "pandas_ta_classic.candles.cdl_darkcloudcover.cdl_darkcloudcover",
    "بانداس_تا_كلاسيك_كاندليس_كدل_دراجونفليدوجي_كدل_دراجونفليدوجي": "pandas_ta_classic.candles.cdl_dragonflydoji.cdl_dragonflydoji",
    "بانداس_تا_كلاسيك_كاندليس_كدل_دوجيستار_كدل_دوجيستار": "pandas_ta_classic.candles.cdl_dojistar.cdl_dojistar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ريسيفال_3_ميثودس_كدل_ريسيفال_3_ميثودس": "pandas_ta_classic.candles.cdl_risefall3methods.cdl_risefall3methods",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ريكشاومان_كدل_ريكشاومان": "pandas_ta_classic.candles.cdl_rickshawman.cdl_rickshawman",
    "بانداس_تا_كلاسيك_كاندليس_كدل_سبينينجتوب_كدل_سبينينجتوب": "pandas_ta_classic.candles.cdl_spinningtop.cdl_spinningtop",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ستاليدباتيرن_كدل_ستاليدباتيرن": "pandas_ta_classic.candles.cdl_stalledpattern.cdl_stalledpattern",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ستيكساندويتش_كدل_ستيكساندويتش": "pandas_ta_classic.candles.cdl_sticksandwich.cdl_sticksandwich",
    "بانداس_تا_كلاسيك_كاندليس_كدل_سيباراتينجلينيس_كدل_سيباراتينجلينيس": "pandas_ta_classic.candles.cdl_separatinglines.cdl_separatinglines",
    "بانداس_تا_كلاسيك_كاندليس_كدل_شوتينجستار_كدل_شوتينجستار": "pandas_ta_classic.candles.cdl_shootingstar.cdl_shootingstar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_شورتلين_كدل_شورتلين": "pandas_ta_classic.candles.cdl_shortline.cdl_shortline",
    "بانداس_تا_كلاسيك_كاندليس_كدل_فريد_3_ريفير_كدل_فريد_3_ريفير": "pandas_ta_classic.candles.cdl_unique3river.cdl_unique3river",
    "بانداس_تا_كلاسيك_كاندليس_كدل_كاونتيراتاك_كدل_كاونتيراتاك": "pandas_ta_classic.candles.cdl_counterattack.cdl_counterattack",
    "بانداس_تا_كلاسيك_كاندليس_كدل_كسيديجاب_3_ميثودس_كدل_كسيديجاب_3_ميثودس": "pandas_ta_classic.candles.cdl_xsidegap3methods.cdl_xsidegap3methods",
    "بانداس_تا_كلاسيك_كاندليس_كدل_كلوسينجماروبوزو_كدل_كلوسينجماروبوزو": "pandas_ta_classic.candles.cdl_closingmarubozu.cdl_closingmarubozu",
    "بانداس_تا_كلاسيك_كاندليس_كدل_كونسيلبابيسوال_كدل_كونسيلبابيسوال": "pandas_ta_classic.candles.cdl_concealbabyswall.cdl_concealbabyswall",
    "بانداس_تا_كلاسيك_كاندليس_كدل_كيكينج_كدل_كيكينج": "pandas_ta_classic.candles.cdl_kicking.cdl_kicking",
    "بانداس_تا_كلاسيك_كاندليس_كدل_كيكينجبيلينجث_كدل_كيكينجبيلينجث": "pandas_ta_classic.candles.cdl_kickingbylength.cdl_kickingbylength",
    "بانداس_تا_كلاسيك_كاندليس_كدل_لاديربوتوم_كدل_لاديربوتوم": "pandas_ta_classic.candles.cdl_ladderbottom.cdl_ladderbottom",
    "بانداس_تا_كلاسيك_كاندليس_كدل_لونجليجيدوجي_كدل_لونجليجيدوجي": "pandas_ta_classic.candles.cdl_longleggeddoji.cdl_longleggeddoji",
    "بانداس_تا_كلاسيك_كاندليس_كدل_لونجلين_كدل_لونجلين": "pandas_ta_classic.candles.cdl_longline.cdl_longline",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ماتشينجلو_كدل_ماتشينجلو": "pandas_ta_classic.candles.cdl_matchinglow.cdl_matchinglow",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ماثولد_كدل_ماثولد": "pandas_ta_classic.candles.cdl_mathold.cdl_mathold",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ماروبوزو_كدل_ماروبوزو": "pandas_ta_classic.candles.cdl_marubozu.cdl_marubozu",
    "بانداس_تا_كلاسيك_كاندليس_كدل_مورنينجدوجيستار_كدل_مورنينجدوجيستار": "pandas_ta_classic.candles.cdl_morningdojistar.cdl_morningdojistar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_مورنينجستار_كدل_مورنينجستار": "pandas_ta_classic.candles.cdl_morningstar.cdl_morningstar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هارامي_كدل_هارامي": "pandas_ta_classic.candles.cdl_harami.cdl_harami",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هاراميكروس_كدل_هاراميكروس": "pandas_ta_classic.candles.cdl_haramicross.cdl_haramicross",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هامير_كدل_هامير": "pandas_ta_classic.candles.cdl_hammer.cdl_hammer",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هانجينجمان_كدل_هانجينجمان": "pandas_ta_classic.candles.cdl_hangingman.cdl_hangingman",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هومينجبيجيون_كدل_هومينجبيجيون": "pandas_ta_classic.candles.cdl_homingpigeon.cdl_homingpigeon",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هيغواف_كدل_هيغواف": "pandas_ta_classic.candles.cdl_highwave.cdl_highwave",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هيكاك_كدل_هيكاك": "pandas_ta_classic.candles.cdl_hikkake.cdl_hikkake",
    "بانداس_تا_كلاسيك_كاندليس_كدل_هيكاكيمود_كدل_هيكاكيمود": "pandas_ta_classic.candles.cdl_hikkakemod.cdl_hikkakemod",
    "بانداس_تا_كلاسيك_كاندليس_كدل_وبسيديجاب_2_كروس_كدل_وبسيديجاب_2_كروس": "pandas_ta_classic.candles.cdl_upsidegap2crows.cdl_upsidegap2crows",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ونيك_كدل_ونيك": "pandas_ta_classic.candles.cdl_onneck.cdl_onneck",
    "بانداس_تا_كلاسيك_كاندليس_كدل_يدينتيكال_3_كروس_كدل_يدينتيكال_3_كروس": "pandas_ta_classic.candles.cdl_identical3crows.cdl_identical3crows",
    "بانداس_تا_كلاسيك_كاندليس_كدل_يفينينجدوجيستار_كدل_يفينينجدوجيستار": "pandas_ta_classic.candles.cdl_eveningdojistar.cdl_eveningdojistar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_يفينينجستار_كدل_يفينينجستار": "pandas_ta_classic.candles.cdl_eveningstar.cdl_eveningstar",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ينجولفينج_كدل_ينجولفينج": "pandas_ta_classic.candles.cdl_engulfing.cdl_engulfing",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ينفيرتيدهامير_كدل_ينفيرتيدهامير": "pandas_ta_classic.candles.cdl_invertedhammer.cdl_invertedhammer",
    "بانداس_تا_كلاسيك_كاندليس_كدل_ينيك_كدل_ينيك": "pandas_ta_classic.candles.cdl_inneck.cdl_inneck",
    "بانداس_تا_كلاسيك_كور_اناليسيس_ينديكاتورس": "pandas_ta_classic.core.AnalysisIndicators",
    "بانداس_تا_كلاسيك_كور_اناليسيس_ينديكاتورس_ستراتيجي": "pandas_ta_classic.core.AnalysisIndicators.strategy",
    "بانداس_تا_كلاسيك_كور_اناليسيس_ينديكاتورس_سلسلة": "pandas_ta_classic.core.AnalysisIndicators.chain",
    "بانداس_تا_كلاسيك_كور_اناليسيس_ينديكاتورس_ونتشين": "pandas_ta_classic.core.AnalysisIndicators.unchain",
    "بانداس_تا_كلاسيك_كور_اناليسيس_ينديكاتورس_ينديكاتورس": "pandas_ta_classic.core.AnalysisIndicators.indicators",
    "بانداس_تا_كلاسيك_كور_ستراتيجي": "pandas_ta_classic.core.Strategy",
    "بانداس_تا_كلاسيك_كور_ستراتيجي_إجمالي_تا": "pandas_ta_classic.core.Strategy.total_ta",
    "بانداس_تا_كلاسيك_كوستوم_إنشاء_دير": "pandas_ta_classic.custom.create_dir",
    "بانداس_تا_كلاسيك_كوستوم_بيند": "pandas_ta_classic.custom.bind",
    "بانداس_تا_كلاسيك_كوستوم_جلب_مودول_فونكتيونس": "pandas_ta_classic.custom.get_module_functions",
    "بانداس_تا_كلاسيك_كوستوم_حمّل_ينديكاتور_مودول": "pandas_ta_classic.custom.load_indicator_module",
    "بانداس_تا_كلاسيك_كوستوم_يمبورت_دير": "pandas_ta_classic.custom.import_dir",
}

PANDAS_TA_CLASSIC_CONSTS = {
}

IMPORT_MODULES = ['pandas_ta_classic', 'pandas_ta_classic.candles.cdl_2crows', 'pandas_ta_classic.candles.cdl_3blackcrows', 'pandas_ta_classic.candles.cdl_3inside', 'pandas_ta_classic.candles.cdl_3linestrike', 'pandas_ta_classic.candles.cdl_3outside', 'pandas_ta_classic.candles.cdl_3starsinsouth', 'pandas_ta_classic.candles.cdl_3whitesoldiers', 'pandas_ta_classic.candles.cdl_abandonedbaby', 'pandas_ta_classic.candles.cdl_advanceblock', 'pandas_ta_classic.candles.cdl_belthold', 'pandas_ta_classic.candles.cdl_breakaway', 'pandas_ta_classic.candles.cdl_closingmarubozu', 'pandas_ta_classic.candles.cdl_concealbabyswall', 'pandas_ta_classic.candles.cdl_counterattack', 'pandas_ta_classic.candles.cdl_darkcloudcover', 'pandas_ta_classic.candles.cdl_doji', 'pandas_ta_classic.candles.cdl_dojistar', 'pandas_ta_classic.candles.cdl_dragonflydoji', 'pandas_ta_classic.candles.cdl_engulfing', 'pandas_ta_classic.candles.cdl_eveningdojistar', 'pandas_ta_classic.candles.cdl_eveningstar', 'pandas_ta_classic.candles.cdl_gapsidesidewhite', 'pandas_ta_classic.candles.cdl_gravestonedoji', 'pandas_ta_classic.candles.cdl_hammer', 'pandas_ta_classic.candles.cdl_hangingman', 'pandas_ta_classic.candles.cdl_harami', 'pandas_ta_classic.candles.cdl_haramicross', 'pandas_ta_classic.candles.cdl_highwave', 'pandas_ta_classic.candles.cdl_hikkake', 'pandas_ta_classic.candles.cdl_hikkakemod', 'pandas_ta_classic.candles.cdl_homingpigeon', 'pandas_ta_classic.candles.cdl_identical3crows', 'pandas_ta_classic.candles.cdl_inneck', 'pandas_ta_classic.candles.cdl_inside', 'pandas_ta_classic.candles.cdl_invertedhammer', 'pandas_ta_classic.candles.cdl_kicking', 'pandas_ta_classic.candles.cdl_kickingbylength', 'pandas_ta_classic.candles.cdl_ladderbottom', 'pandas_ta_classic.candles.cdl_longleggeddoji', 'pandas_ta_classic.candles.cdl_longline', 'pandas_ta_classic.candles.cdl_marubozu', 'pandas_ta_classic.candles.cdl_matchinglow', 'pandas_ta_classic.candles.cdl_mathold', 'pandas_ta_classic.candles.cdl_morningdojistar', 'pandas_ta_classic.candles.cdl_morningstar', 'pandas_ta_classic.candles.cdl_onneck', 'pandas_ta_classic.candles.cdl_pattern', 'pandas_ta_classic.candles.cdl_piercing', 'pandas_ta_classic.candles.cdl_rickshawman', 'pandas_ta_classic.candles.cdl_risefall3methods', 'pandas_ta_classic.candles.cdl_separatinglines', 'pandas_ta_classic.candles.cdl_shootingstar', 'pandas_ta_classic.candles.cdl_shortline', 'pandas_ta_classic.candles.cdl_spinningtop', 'pandas_ta_classic.candles.cdl_stalledpattern', 'pandas_ta_classic.candles.cdl_sticksandwich', 'pandas_ta_classic.candles.cdl_takuri', 'pandas_ta_classic.candles.cdl_tasukigap', 'pandas_ta_classic.candles.cdl_thrusting', 'pandas_ta_classic.candles.cdl_tristar', 'pandas_ta_classic.candles.cdl_unique3river', 'pandas_ta_classic.candles.cdl_upsidegap2crows', 'pandas_ta_classic.candles.cdl_xsidegap3methods', 'pandas_ta_classic.candles.cdl_z', 'pandas_ta_classic.candles.ha', 'pandas_ta_classic.core', 'pandas_ta_classic.custom', 'pandas_ta_classic.cycles.dsp', 'pandas_ta_classic.cycles.ebsw', 'pandas_ta_classic.cycles.ht_dcperiod', 'pandas_ta_classic.cycles.ht_dcphase', 'pandas_ta_classic.cycles.ht_phasor', 'pandas_ta_classic.cycles.ht_sine', 'pandas_ta_classic.cycles.ht_trendmode', 'pandas_ta_classic.cycles.msw', 'pandas_ta_classic.math.acos', 'pandas_ta_classic.math.add', 'pandas_ta_classic.math.asin', 'pandas_ta_classic.math.atan', 'pandas_ta_classic.math.ceil', 'pandas_ta_classic.math.cos', 'pandas_ta_classic.math.cosh', 'pandas_ta_classic.math.div', 'pandas_ta_classic.math.exp', 'pandas_ta_classic.math.floor', 'pandas_ta_classic.math.ln', 'pandas_ta_classic.math.log10', 'pandas_ta_classic.math.maxindex', 'pandas_ta_classic.math.minindex', 'pandas_ta_classic.math.minmax', 'pandas_ta_classic.math.minmaxindex', 'pandas_ta_classic.math.mult', 'pandas_ta_classic.math.npabs', 'pandas_ta_classic.math.npround', 'pandas_ta_classic.math.rolling_max', 'pandas_ta_classic.math.rolling_min', 'pandas_ta_classic.math.rolling_sum', 'pandas_ta_classic.math.sin', 'pandas_ta_classic.math.sinh', 'pandas_ta_classic.math.sqrt', 'pandas_ta_classic.math.sub', 'pandas_ta_classic.math.tan', 'pandas_ta_classic.math.tanh', 'pandas_ta_classic.math.todeg', 'pandas_ta_classic.math.torad', 'pandas_ta_classic.math.trunc', 'pandas_ta_classic.momentum.ao', 'pandas_ta_classic.momentum.apo', 'pandas_ta_classic.momentum.bias', 'pandas_ta_classic.momentum.bop', 'pandas_ta_classic.momentum.brar', 'pandas_ta_classic.momentum.cci', 'pandas_ta_classic.momentum.cfo', 'pandas_ta_classic.momentum.cg', 'pandas_ta_classic.momentum.cmo', 'pandas_ta_classic.momentum.coppock', 'pandas_ta_classic.momentum.cti', 'pandas_ta_classic.momentum.dm', 'pandas_ta_classic.momentum.er', 'pandas_ta_classic.momentum.eri', 'pandas_ta_classic.momentum.fisher', 'pandas_ta_classic.momentum.fosc', 'pandas_ta_classic.momentum.inertia', 'pandas_ta_classic.momentum.kdj', 'pandas_ta_classic.momentum.kst', 'pandas_ta_classic.momentum.lrsi', 'pandas_ta_classic.momentum.macd', 'pandas_ta_classic.momentum.macdext', 'pandas_ta_classic.momentum.macdfix', 'pandas_ta_classic.momentum.mom', 'pandas_ta_classic.momentum.pgo', 'pandas_ta_classic.momentum.po', 'pandas_ta_classic.momentum.ppo', 'pandas_ta_classic.momentum.psl', 'pandas_ta_classic.momentum.pvo', 'pandas_ta_classic.momentum.qqe', 'pandas_ta_classic.momentum.roc', 'pandas_ta_classic.momentum.rocp', 'pandas_ta_classic.momentum.rocr', 'pandas_ta_classic.momentum.rocr100', 'pandas_ta_classic.momentum.rsi', 'pandas_ta_classic.momentum.rsx', 'pandas_ta_classic.momentum.rvgi', 'pandas_ta_classic.momentum.slope', 'pandas_ta_classic.momentum.smc_sweep', 'pandas_ta_classic.momentum.smi', 'pandas_ta_classic.momentum.squeeze', 'pandas_ta_classic.momentum.squeeze_pro', 'pandas_ta_classic.momentum.stc', 'pandas_ta_classic.momentum.stoch', 'pandas_ta_classic.momentum.stochf', 'pandas_ta_classic.momentum.stochrsi', 'pandas_ta_classic.momentum.td_seq', 'pandas_ta_classic.momentum.trix', 'pandas_ta_classic.momentum.trixh', 'pandas_ta_classic.momentum.tsi', 'pandas_ta_classic.momentum.uo', 'pandas_ta_classic.momentum.vwmacd', 'pandas_ta_classic.momentum.willr', 'pandas_ta_classic.overlap.alma', 'pandas_ta_classic.overlap.avgprice', 'pandas_ta_classic.overlap.dema', 'pandas_ta_classic.overlap.ema', 'pandas_ta_classic.overlap.fwma', 'pandas_ta_classic.overlap.hilo', 'pandas_ta_classic.overlap.hl2', 'pandas_ta_classic.overlap.hlc3', 'pandas_ta_classic.overlap.hma', 'pandas_ta_classic.overlap.ht_trendline', 'pandas_ta_classic.overlap.hwma', 'pandas_ta_classic.overlap.ichimoku', 'pandas_ta_classic.overlap.jma', 'pandas_ta_classic.overlap.kama', 'pandas_ta_classic.overlap.linreg', 'pandas_ta_classic.overlap.linregangle', 'pandas_ta_classic.overlap.linregintercept', 'pandas_ta_classic.overlap.linregslope', 'pandas_ta_classic.overlap.ma', 'pandas_ta_classic.overlap.mama', 'pandas_ta_classic.overlap.mavp', 'pandas_ta_classic.overlap.mcgd', 'pandas_ta_classic.overlap.medprice', 'pandas_ta_classic.overlap.midpoint', 'pandas_ta_classic.overlap.midprice', 'pandas_ta_classic.overlap.mmar', 'pandas_ta_classic.overlap.ohlc4', 'pandas_ta_classic.overlap.pwma', 'pandas_ta_classic.overlap.rainbow', 'pandas_ta_classic.overlap.rma', 'pandas_ta_classic.overlap.sinwma', 'pandas_ta_classic.overlap.sma', 'pandas_ta_classic.overlap.ssf', 'pandas_ta_classic.overlap.supertrend', 'pandas_ta_classic.overlap.swma', 'pandas_ta_classic.overlap.t3', 'pandas_ta_classic.overlap.tema', 'pandas_ta_classic.overlap.trima', 'pandas_ta_classic.overlap.tsf', 'pandas_ta_classic.overlap.typprice', 'pandas_ta_classic.overlap.vidya', 'pandas_ta_classic.overlap.vwap', 'pandas_ta_classic.overlap.vwma', 'pandas_ta_classic.overlap.wcp', 'pandas_ta_classic.overlap.wma', 'pandas_ta_classic.overlap.zlma', 'pandas_ta_classic.performance.drawdown', 'pandas_ta_classic.performance.log_return', 'pandas_ta_classic.performance.percent_return', 'pandas_ta_classic.statistics.beta', 'pandas_ta_classic.statistics.correl', 'pandas_ta_classic.statistics.entropy', 'pandas_ta_classic.statistics.kurtosis', 'pandas_ta_classic.statistics.mad', 'pandas_ta_classic.statistics.md', 'pandas_ta_classic.statistics.median', 'pandas_ta_classic.statistics.quantile', 'pandas_ta_classic.statistics.skew', 'pandas_ta_classic.statistics.stderr', 'pandas_ta_classic.statistics.stdev', 'pandas_ta_classic.statistics.tos_stdevall', 'pandas_ta_classic.statistics.variance', 'pandas_ta_classic.statistics.zscore', 'pandas_ta_classic.trend.adx', 'pandas_ta_classic.trend.adxr', 'pandas_ta_classic.trend.amat', 'pandas_ta_classic.trend.aroon', 'pandas_ta_classic.trend.chop', 'pandas_ta_classic.trend.cksp', 'pandas_ta_classic.trend.cpr', 'pandas_ta_classic.trend.decay', 'pandas_ta_classic.trend.decreasing', 'pandas_ta_classic.trend.dpo', 'pandas_ta_classic.trend.dx', 'pandas_ta_classic.trend.edecay', 'pandas_ta_classic.trend.increasing', 'pandas_ta_classic.trend.long_run', 'pandas_ta_classic.trend.minus_dm', 'pandas_ta_classic.trend.plus_dm', 'pandas_ta_classic.trend.pmax', 'pandas_ta_classic.trend.psar', 'pandas_ta_classic.trend.qstick', 'pandas_ta_classic.trend.sarext', 'pandas_ta_classic.trend.short_run', 'pandas_ta_classic.trend.tsignals', 'pandas_ta_classic.trend.ttm_trend', 'pandas_ta_classic.trend.vhf', 'pandas_ta_classic.trend.vortex', 'pandas_ta_classic.trend.xsignals', 'pandas_ta_classic.volatility.aberration', 'pandas_ta_classic.volatility.accbands', 'pandas_ta_classic.volatility.atr', 'pandas_ta_classic.volatility.avolume', 'pandas_ta_classic.volatility.bbands', 'pandas_ta_classic.volatility.ce', 'pandas_ta_classic.volatility.cvi', 'pandas_ta_classic.volatility.donchian', 'pandas_ta_classic.volatility.hvol', 'pandas_ta_classic.volatility.hwc', 'pandas_ta_classic.volatility.kc', 'pandas_ta_classic.volatility.massi', 'pandas_ta_classic.volatility.natr', 'pandas_ta_classic.volatility.pdist', 'pandas_ta_classic.volatility.rvi', 'pandas_ta_classic.volatility.thermo', 'pandas_ta_classic.volatility.true_range', 'pandas_ta_classic.volatility.ui', 'pandas_ta_classic.volume.ad', 'pandas_ta_classic.volume.adosc', 'pandas_ta_classic.volume.aobv', 'pandas_ta_classic.volume.cmf', 'pandas_ta_classic.volume.efi', 'pandas_ta_classic.volume.emv', 'pandas_ta_classic.volume.eom', 'pandas_ta_classic.volume.kvo', 'pandas_ta_classic.volume.marketfi', 'pandas_ta_classic.volume.mfi', 'pandas_ta_classic.volume.nvi', 'pandas_ta_classic.volume.obv', 'pandas_ta_classic.volume.pvi', 'pandas_ta_classic.volume.pvol', 'pandas_ta_classic.volume.pvr', 'pandas_ta_classic.volume.pvt', 'pandas_ta_classic.volume.vfi', 'pandas_ta_classic.volume.vosc', 'pandas_ta_classic.volume.vp', 'pandas_ta_classic.volume.wad']
IMPORT_CHECK = r"(?<![\w.])(?:pandas_ta_classic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDAS_TA_CLASSIC_HELP = [
    "# pandas_ta_classic - مكتبة pandas_ta_classic للغة APL",
]

_PANDAS_TA_CLASSIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandas_ta_classic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDAS_TA_CLASSIC_CONSTS:
        return PANDAS_TA_CLASSIC_CONSTS[word]
    if word in PANDAS_TA_CLASSIC_FUNCS:
        return PANDAS_TA_CLASSIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDAS_TA_CLASSIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDAS_TA_CLASSIC_TOKEN.sub(_pandas_ta_classic_replace, text)
