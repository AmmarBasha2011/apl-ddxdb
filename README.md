Last updated: 2026-12-23

# مكتبة ddxdb للغة APL

مكتبة ddxdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ddxdb`.

## التثبيت

```
عمار مكتبة تحميل ddxdb
```

أو من داخل مشروعك:

```apl
استورد ddxdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ddxdb`، فلازم تكون متسطبة:

```
pip install ddxdb[datafusion]
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 71، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_اد_اوتبوتس` | `ddxdb.ad.Outputs` | دالة |
| `مكتبة_اد_بريبار` | `ddxdb.ad.prepare` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند` | `ddxdb.ad.DataFusionBackend` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_أسقط_تابل` | `ddxdb.ad.DataFusionBackend.drop_table` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_بلان_سقل` | `ddxdb.ad.DataFusionBackend.plan_sql` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_بلان_مفتاح` | `ddxdb.ad.DataFusionBackend.plan_key` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_ريتورنس_روس` | `ddxdb.ad.DataFusionBackend.returns_rows` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_ريتورنس_روس_كومبيليد` | `ddxdb.ad.DataFusionBackend.returns_rows_compiled` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_سيسيون_مفتاح` | `ddxdb.ad.DataFusionBackend.session_key` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_سيليكت_كل` | `ddxdb.ad.DataFusionBackend.select_all` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_عرض_سقل` | `ddxdb.ad.DataFusionBackend.view_sql` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_كومبيل` | `ddxdb.ad.DataFusionBackend.compile` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_ماتيرياليز` | `ddxdb.ad.DataFusionBackend.materialize` | دالة |
| `مكتبة_اد_بيانات_فوسيون_باكيند_ماتيرياليز_كومبيليد` | `ddxdb.ad.DataFusionBackend.materialize_compiled` | دالة |
| `مكتبة_اد_جراد` | `ddxdb.ad.grad` | دالة |
| `مكتبة_اد_جفب` | `ddxdb.ad.jvp` | دالة |
| `مكتبة_اد_داتافرام` | `ddxdb.ad.dataframe` | دالة |
| `مكتبة_اد_ريجيستير_إيقاف_جرادينت` | `ddxdb.ad.register_stop_gradient` | دالة |
| `مكتبة_اد_سقل` | `ddxdb.ad.sql` | دالة |
| `مكتبة_اد_سقل_كل` | `ddxdb.ad.sql_all` | دالة |
| `مكتبة_اد_شغّل` | `ddxdb.ad.run` | دالة |
| `مكتبة_اد_فجب` | `ddxdb.ad.vjp` | دالة |
| `مكتبة_اوتبوت_تابل` | `ddxdb.OutputTable` | دالة |
| `مكتبة_اوتبوت_تابل_كويري` | `ddxdb.OutputTable.query` | دالة |
| `مكتبة_باكوارد_بروجرام` | `ddxdb.BackwardProgram` | دالة |
| `مكتبة_باكوارد_بروجرام_ستيبس` | `ddxdb.BackwardProgram.steps` | دالة |
| `مكتبة_باكوارد_بروجرام_ينتيرميديات_ستيبس` | `ddxdb.BackwardProgram.intermediate_steps` | دالة |
| `مكتبة_باكيند` | `ddxdb.Backend` | دالة |
| `مكتبة_باكيند_أسقط_تابل` | `ddxdb.Backend.drop_table` | دالة |
| `مكتبة_باكيند_بلان_سقل` | `ddxdb.Backend.plan_sql` | دالة |
| `مكتبة_باكيند_بلان_مفتاح` | `ddxdb.Backend.plan_key` | دالة |
| `مكتبة_باكيند_ريتورنس_روس` | `ddxdb.Backend.returns_rows` | دالة |
| `مكتبة_باكيند_ريتورنس_روس_كومبيليد` | `ddxdb.Backend.returns_rows_compiled` | دالة |
| `مكتبة_باكيند_سيسيون_مفتاح` | `ddxdb.Backend.session_key` | دالة |
| `مكتبة_باكيند_سيليكت_كل` | `ddxdb.Backend.select_all` | دالة |
| `مكتبة_باكيند_عرض_سقل` | `ddxdb.Backend.view_sql` | دالة |
| `مكتبة_باكيند_كومبيل` | `ddxdb.Backend.compile` | دالة |
| `مكتبة_باكيند_ماتيرياليز` | `ddxdb.Backend.materialize` | دالة |
| `مكتبة_باكيند_ماتيرياليز_كومبيليد` | `ddxdb.Backend.materialize_compiled` | دالة |
| `مكتبة_بروجرامس` | `ddxdb.Programs` | دالة |
| `مكتبة_بريبار` | `ddxdb.prepare` | دالة |
| `مكتبة_بريباريد` | `ddxdb.Prepared` | دالة |
| `مكتبة_بريباريد_شغّل` | `ddxdb.Prepared.run` | دالة |
| `مكتبة_تانجينت` | `ddxdb.Tangent` | دالة |
| `مكتبة_تشيك` | `ddxdb.Check` | دالة |
| `مكتبة_داتافوسيون_كونتيكست` | `ddxdb.datafusion.Context` | دالة |
| `مكتبة_داتافوسيون_كونتيكست_سقل` | `ddxdb.datafusion.Context.sql` | دالة |
| `مكتبة_دوكدب_إنشاء_فونكتيون` | `ddxdb.duckdb.create_function` | دالة |
| `مكتبة_دوكدب_بريبار` | `ddxdb.duckdb.prepare` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند` | `ddxdb.duckdb.DuckDBBackend` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_أسقط_تابل` | `ddxdb.duckdb.DuckDBBackend.drop_table` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_بلان_سقل` | `ddxdb.duckdb.DuckDBBackend.plan_sql` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_بلان_مفتاح` | `ddxdb.duckdb.DuckDBBackend.plan_key` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_ريتورنس_روس` | `ddxdb.duckdb.DuckDBBackend.returns_rows` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_ريتورنس_روس_كومبيليد` | `ddxdb.duckdb.DuckDBBackend.returns_rows_compiled` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_سيسيون_مفتاح` | `ddxdb.duckdb.DuckDBBackend.session_key` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_سيليكت_كل` | `ddxdb.duckdb.DuckDBBackend.select_all` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_عرض_سقل` | `ddxdb.duckdb.DuckDBBackend.view_sql` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_كومبيل` | `ddxdb.duckdb.DuckDBBackend.compile` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_ماتيرياليز` | `ddxdb.duckdb.DuckDBBackend.materialize` | دالة |
| `مكتبة_دوكدب_دوك_DB_باكيند_ماتيرياليز_كومبيليد` | `ddxdb.duckdb.DuckDBBackend.materialize_compiled` | دالة |
| `مكتبة_دوكدب_سقل` | `ddxdb.duckdb.sql` | دالة |
| `مكتبة_دوكدب_سقل_كل` | `ddxdb.duckdb.sql_all` | دالة |
| `مكتبة_دوكدب_كورسور` | `ddxdb.duckdb.cursor` | دالة |
| `مكتبة_ريوريت` | `ddxdb.rewrite` | دالة |
| `مكتبة_ريوريتين` | `ddxdb.Rewritten` | دالة |
| `مكتبة_ريوريتين_ريليس` | `ddxdb.Rewritten.release` | دالة |
| `مكتبة_ستيب` | `ddxdb.Step` | دالة |
| `مكتبة_فوروارد_بروجرام` | `ddxdb.ForwardProgram` | دالة |
| `مكتبة_فوروارد_بروجرام_ستيبس` | `ddxdb.ForwardProgram.steps` | دالة |
| `مكتبة_ينبوت_تابل` | `ddxdb.InputTable` | دالة |
| `مكتبة_اد_STOP_جرادينت` | `ddxdb.ad.STOP_GRADIENT` | ثابت |
| `مكتبة_دوكدب_STOP_جرادينت` | `ddxdb.duckdb.STOP_GRADIENT` | ثابت |
