Last updated: 2026-12-08

# مكتبة pywellgeo للغة APL

مكتبة pywellgeo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pywellgeo`.

## التثبيت

```
عمار مكتبة تحميل pywellgeo
```

أو من داخل مشروعك:

```apl
استورد pywellgeo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pywellgeo`، فلازم تكون متسطبة:

```
pip install pywellgeo
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 45، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب` | `pywellgeo.transformations.azim_dip.AzimDip` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_ازيمديب_2_فيكتور` | `pywellgeo.transformations.azim_dip.AzimDip.azimdip2Vector` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_ازيمديب_2_نورمال` | `pywellgeo.transformations.azim_dip.AzimDip.azimdip2normal` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_انسخ` | `pywellgeo.transformations.azim_dip.AzimDip.copy` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_بلان_2_نورمال` | `pywellgeo.transformations.azim_dip.AzimDip.plane2normal` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_بلان_2_نورمال_ريف` | `pywellgeo.transformations.azim_dip.AzimDip.plane2normal_ref` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_تيست` | `pywellgeo.transformations.azim_dip.AzimDip.test` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_سوابسيجن` | `pywellgeo.transformations.azim_dip.AzimDip.swapsign` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_سوابنورمال` | `pywellgeo.transformations.azim_dip.AzimDip.swapnormal` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_فروم_فيكتور` | `pywellgeo.transformations.azim_dip.AzimDip.from_vector` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_ازيم_ديب_نورماليز_فيكتور` | `pywellgeo.transformations.azim_dip.AzimDip.normalize_vector` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_تشيك_تيني` | `pywellgeo.transformations.azim_dip.checkTiny` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_بلان_بيتش_فروم_فيكتورس` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.plane_pitch_from_vectors` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_بلانيس_ينتيرسيكت` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.planes_intersect` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_جلوبال` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2global` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_جلوبال_ورينتاتيون` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2global_orientation` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_لوكال` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2local` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_ترانسفورم_2_لوكال_ورينتاتيون` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.transform2local_orientation` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_تيست` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.test` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_روتز` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.rotz` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_روتكس` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.rotx` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_روتي` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.roty` | دالة |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_كوردينات_ترانسفورماتيون_سطر_بلان_ينتيرسيكت` | `pywellgeo.transformations.coordinate_transformation.CoordinateTransformation.line_plane_intersect` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_اقرأ_ينبوت` | `pywellgeo.well_data.dc1dwell.read_input` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_جد_كود_بيناري_سيرتش` | `pywellgeo.well_data.dc1dwell.find_kod_binary_search` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل` | `pywellgeo.well_data.dc1dwell.Dc1dwell` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_برودوكتيفيتي` | `pywellgeo.well_data.dc1dwell.Dc1dwell.productivity` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_تبرودوكتيون` | `pywellgeo.well_data.dc1dwell.Dc1dwell.tproduction` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_جلب_بارامس` | `pywellgeo.well_data.dc1dwell.Dc1dwell.get_params` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_جلب_بسيودو_كوب` | `pywellgeo.well_data.dc1dwell.Dc1dwell.getPseudoKop` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_حدّث_بارامس` | `pywellgeo.well_data.dc1dwell.Dc1dwell.update_params` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_حدّث_ريستيمب` | `pywellgeo.well_data.dc1dwell.Dc1dwell.update_restemp` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_دب_سيفون` | `pywellgeo.well_data.dc1dwell.Dc1dwell.dp_syphon` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_دب_فريكتيون` | `pywellgeo.well_data.dc1dwell.Dc1dwell.dp_friction` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_فروم_كونفيجفيل` | `pywellgeo.well_data.dc1dwell.Dc1dwell.from_configfile` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_كالكولات_DP` | `pywellgeo.well_data.dc1dwell.Dc1dwell.calculateDP` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_كالكولات_DP_قفول` | `pywellgeo.well_data.dc1dwell.Dc1dwell.calculateDP_qvol` | دالة |
| `بيويلجيو_ويل_بيانات_دك_1_دويل_دك_1_دويل_كالكولات_قفول` | `pywellgeo.well_data.dc1dwell.Dc1dwell.calculateQvol` | دالة |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس` | `pywellgeo.well_data.names_constants.Constants` | دالة |
| `بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_جلب_ويل_بريس` | `pywellgeo.well_data.water_properties.getWellPres` | دالة |
| `بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_دينسيتي` | `pywellgeo.well_data.water_properties.density` | دالة |
| `بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_فيسكوسيتي` | `pywellgeo.well_data.water_properties.viscosity` | دالة |
| `بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_فيسكوسيتي_كيستين` | `pywellgeo.well_data.water_properties.viscosityKestin` | دالة |
| `بيويلجيو_ويل_بيانات_واتير_بروبيرتيس_هيتكاباسيتي` | `pywellgeo.well_data.water_properties.heatcapacity` | دالة |
| `بيويلجيو_ترانسفورماتيونس_ازيم_ديب_TINY` | `pywellgeo.transformations.azim_dip.TINY` | ثابت |
| `بيويلجيو_ترانسفورماتيونس_كوردينات_ترانسفورماتيون_TINY` | `pywellgeo.transformations.coordinate_transformation.TINY` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_BAR_SI` | `pywellgeo.well_data.names_constants.Constants.BAR_SI` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_DARCY` | `pywellgeo.well_data.names_constants.Constants.DARCY` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_INCH_SI` | `pywellgeo.well_data.names_constants.Constants.INCH_SI` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_SI_BAR` | `pywellgeo.well_data.names_constants.Constants.SI_BAR` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_SI_INCH` | `pywellgeo.well_data.names_constants.Constants.SI_INCH` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_مينويلبور` | `pywellgeo.well_data.names_constants.Constants.MAINWELLBORE` | ثابت |
| `بيويلجيو_ويل_بيانات_ناميس_كونستانتس_كونستانتس_ويلتري` | `pywellgeo.well_data.names_constants.Constants.WELLTREE` | ثابت |
