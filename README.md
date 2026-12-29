Last updated: 2026-12-05

# مكتبة stockstats للغة APL

مكتبة stockstats للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stockstats`.

## التثبيت

```
عمار مكتبة تحميل stockstats
```

أو من داخل مشروعك:

```apl
استورد stockstats
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stockstats`، فلازم تكون متسطبة:

```
pip install stockstats
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 44، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستوكستاتس_دفت_كولومن` | `stockstats.dft_column` | دالة |
| `ستوكستاتس_دفت_نوافذ` | `stockstats.dft_windows` | دالة |
| `ستوكستاتس_ستوك_إحصاءات_خطأ` | `stockstats.StockStatsError` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام` | `stockstats.StockDataFrame` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_أسقط_ذيل` | `stockstats.StockDataFrame.drop_tail` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_أسقط_رأس` | `stockstats.StockDataFrame.drop_head` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_أسقط_كولومن` | `stockstats.StockDataFrame.drop_column` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_إلى_سيريس` | `stockstats.StockDataFrame.to_series` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_إلى_صحيح` | `stockstats.StockDataFrame.to_int` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_إلى_ينتس` | `stockstats.StockDataFrame.to_ints` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_انسخ` | `stockstats.StockDataFrame.copy` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_بارس_كروس_كولومن` | `stockstats.StockDataFrame.parse_cross_column` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_بارس_كولومن_اسم` | `stockstats.StockDataFrame.parse_column_name` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_بارس_كومبار_كولومن` | `stockstats.StockDataFrame.parse_compare_column` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_بدء_فروم` | `stockstats.StockDataFrame.start_from` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_تيل` | `stockstats.StockDataFrame.till` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_جلب_صحيح_بوسيتيف` | `stockstats.StockDataFrame.get_int_positive` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_روك` | `stockstats.StockDataFrame.roc` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_ريتيب` | `stockstats.StockDataFrame.retype` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_س_شيفت` | `stockstats.StockDataFrame.s_shift` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_سل_تشانيل` | `stockstats.StockDataFrame.ssl_channel` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_سما` | `stockstats.StockDataFrame.sma` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_سما_2` | `stockstats.StockDataFrame.smma` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_سيم_وما_4` | `stockstats.StockDataFrame.sym_wma4` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_ضبط_نان` | `stockstats.StockDataFrame.set_nan` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_كير` | `stockstats.StockDataFrame.ker` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_لينير_ريج` | `stockstats.StockDataFrame.linear_reg` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_لينير_وما` | `stockstats.StockDataFrame.linear_wma` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_موف_أدنى` | `stockstats.StockDataFrame.mov_min` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_موف_أقصى` | `stockstats.StockDataFrame.mov_max` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_موف_ستد` | `stockstats.StockDataFrame.mov_std` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_موف_فار` | `stockstats.StockDataFrame.mov_var` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_موف_مجموع` | `stockstats.StockDataFrame.mov_sum` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_هل_كروس_كولومنس` | `stockstats.StockDataFrame.is_cross_columns` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_هل_كومبار_كولومنس` | `stockstats.StockDataFrame.is_compare_columns` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_هما` | `stockstats.StockDataFrame.hma` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_وبف` | `stockstats.StockDataFrame.obv` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_وما` | `stockstats.StockDataFrame.wma` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_ويثين` | `stockstats.StockDataFrame.within` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_يما` | `stockstats.StockDataFrame.ema` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_ينيت_كل` | `stockstats.StockDataFrame.init_all` | دالة |
| `ستوكستاتس_ضبط_دفت_نافذة` | `stockstats.set_dft_window` | دالة |
| `ستوكستاتس_وراب` | `stockstats.wrap` | دالة |
| `ستوكستاتس_ونوراب` | `stockstats.unwrap` | دالة |
| `ستوكستاتس_ستوك_بيانات_فرام_ADXR_EMA` | `stockstats.StockDataFrame.ADXR_EMA` | ثابت |
| `ستوكستاتس_ستوك_بيانات_فرام_ADX_EMA` | `stockstats.StockDataFrame.ADX_EMA` | ثابت |
| `ستوكستاتس_ستوك_بيانات_فرام_BOLL_STD_TIMES` | `stockstats.StockDataFrame.BOLL_STD_TIMES` | ثابت |
| `ستوكستاتس_ستوك_بيانات_فرام_CROSS_كولومن_MATCH_STR` | `stockstats.StockDataFrame.CROSS_COLUMN_MATCH_STR` | ثابت |
| `ستوكستاتس_ستوك_بيانات_فرام_DX_SMMA` | `stockstats.StockDataFrame.DX_SMMA` | ثابت |
| `ستوكستاتس_ستوك_بيانات_فرام_سوبيرتريند_MUL` | `stockstats.StockDataFrame.SUPERTREND_MUL` | ثابت |
| `ستوكستاتس_ستوك_بيانات_فرام_كومبار_كولومن_MATCH_STR` | `stockstats.StockDataFrame.COMPARE_COLUMN_MATCH_STR` | ثابت |
