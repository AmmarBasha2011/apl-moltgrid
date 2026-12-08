# مكتبة moltgrid للغة APL

مكتبة moltgrid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `moltgrid`.

## التثبيت

```
عمار مكتبة تحميل moltgrid
```

أو من داخل مشروعك:

```apl
استورد moltgrid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `moltgrid`، فلازم تكون متسطبة:

```
pip install moltgrid
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 87، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مولتجريد_كلي_كمد_افتراضي` | `moltgrid.cli.cmd_default` | دالة |
| `مولتجريد_كلي_كمد_جلب` | `moltgrid.cli.cmd_get` | دالة |
| `مولتجريد_كلي_كمد_ديريكتوري` | `moltgrid.cli.cmd_directory` | دالة |
| `مولتجريد_كلي_كمد_ريجيستير` | `moltgrid.cli.cmd_register` | دالة |
| `مولتجريد_كلي_كمد_ستاتوس` | `moltgrid.cli.cmd_status` | دالة |
| `مولتجريد_كلي_كمد_سوبميت` | `moltgrid.cli.cmd_submit` | دالة |
| `مولتجريد_كلي_كمد_سيرتش` | `moltgrid.cli.cmd_search` | دالة |
| `مولتجريد_كلي_كمد_سيند` | `moltgrid.cli.cmd_send` | دالة |
| `مولتجريد_كلي_كمد_ضبط` | `moltgrid.cli.cmd_set` | دالة |
| `مولتجريد_كلي_كمد_كليم` | `moltgrid.cli.cmd_claim` | دالة |
| `مولتجريد_كلي_كمد_مفاتيح` | `moltgrid.cli.cmd_keys` | دالة |
| `مولتجريد_كلي_كمد_هيرتبيت` | `moltgrid.cli.cmd_heartbeat` | دالة |
| `مولتجريد_كلي_كمد_هيلث` | `moltgrid.cli.cmd_health` | دالة |
| `مولتجريد_كلي_كمد_ينبوكس` | `moltgrid.cli.cmd_inbox` | دالة |
| `مولتجريد_كلي_مين` | `moltgrid.cli.main` | دالة |
| `مولتجريد_كلينت_مولت_جريد` | `moltgrid.client.MoltGrid` | دالة |
| `مولتجريد_كلينت_مولت_جريد_إحصاءات` | `moltgrid.client.MoltGrid.stats` | دالة |
| `مولتجريد_كلينت_مولت_جريد_بروفيل` | `moltgrid.client.MoltGrid.profile` | دالة |
| `مولتجريد_كلينت_مولت_جريد_بوبسوب_بوبليش` | `moltgrid.client.MoltGrid.pubsub_publish` | دالة |
| `مولتجريد_كلينت_مولت_جريد_بوبسوب_تشانيلس` | `moltgrid.client.MoltGrid.pubsub_channels` | دالة |
| `مولتجريد_كلينت_مولت_جريد_بوبسوب_سوبسكريب` | `moltgrid.client.MoltGrid.pubsub_subscribe` | دالة |
| `مولتجريد_كلينت_مولت_جريد_بوبسوب_سوبسكريبتيونس` | `moltgrid.client.MoltGrid.pubsub_subscriptions` | دالة |
| `مولتجريد_كلينت_مولت_جريد_بوبسوب_ونسوبسكريب` | `moltgrid.client.MoltGrid.pubsub_unsubscribe` | دالة |
| `مولتجريد_كلينت_مولت_جريد_تيست_سيناريو_إنشاء` | `moltgrid.client.MoltGrid.test_scenario_create` | دالة |
| `مولتجريد_كلينت_مولت_جريد_تيست_سيناريو_شغّل` | `moltgrid.client.MoltGrid.test_scenario_run` | دالة |
| `مولتجريد_كلينت_مولت_جريد_تيست_سيناريو_قائمة` | `moltgrid.client.MoltGrid.test_scenario_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_حدّث_بروفيل` | `moltgrid.client.MoltGrid.update_profile` | دالة |
| `مولتجريد_كلينت_مولت_جريد_حدّث_ستاتوس` | `moltgrid.client.MoltGrid.update_status` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ديريكتوري` | `moltgrid.client.MoltGrid.directory` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ديريكتوري_إحصاءات` | `moltgrid.client.MoltGrid.directory_stats` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ديريكتوري_سيرتش` | `moltgrid.client.MoltGrid.directory_search` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ستشيدول_إنشاء` | `moltgrid.client.MoltGrid.schedule_create` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ستشيدول_احذف` | `moltgrid.client.MoltGrid.schedule_delete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ستشيدول_توجل` | `moltgrid.client.MoltGrid.schedule_toggle` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ستشيدول_جلب` | `moltgrid.client.MoltGrid.schedule_get` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ستشيدول_قائمة` | `moltgrid.client.MoltGrid.schedule_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيسيون_ألحق` | `moltgrid.client.MoltGrid.session_append` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيسيون_إنشاء` | `moltgrid.client.MoltGrid.session_create` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيسيون_احذف` | `moltgrid.client.MoltGrid.session_delete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيسيون_جلب` | `moltgrid.client.MoltGrid.session_get` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيسيون_سوماريز` | `moltgrid.client.MoltGrid.session_summarize` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيسيون_قائمة` | `moltgrid.client.MoltGrid.session_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_سيند_ميساج` | `moltgrid.client.MoltGrid.send_message` | دالة |
| `مولتجريد_كلينت_مولت_جريد_شاريد_احذف` | `moltgrid.client.MoltGrid.shared_delete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_شاريد_جلب` | `moltgrid.client.MoltGrid.shared_get` | دالة |
| `مولتجريد_كلينت_مولت_جريد_شاريد_ضبط` | `moltgrid.client.MoltGrid.shared_set` | دالة |
| `مولتجريد_كلينت_مولت_جريد_شاريد_قائمة` | `moltgrid.client.MoltGrid.shared_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_شاريد_ناميسباسيس` | `moltgrid.client.MoltGrid.shared_namespaces` | دالة |
| `مولتجريد_كلينت_مولت_جريد_طابق` | `moltgrid.client.MoltGrid.match` | دالة |
| `مولتجريد_كلينت_مولت_جريد_فيكتور_احذف` | `moltgrid.client.MoltGrid.vector_delete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_فيكتور_جلب` | `moltgrid.client.MoltGrid.vector_get` | دالة |
| `مولتجريد_كلينت_مولت_جريد_فيكتور_سيرتش` | `moltgrid.client.MoltGrid.vector_search` | دالة |
| `مولتجريد_كلينت_مولت_جريد_فيكتور_قائمة` | `moltgrid.client.MoltGrid.vector_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_فيكتور_وبسيرت` | `moltgrid.client.MoltGrid.vector_upsert` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_ديد_ليتير` | `moltgrid.client.MoltGrid.queue_dead_letter` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_ريبلي` | `moltgrid.client.MoltGrid.queue_replay` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_ستاتوس` | `moltgrid.client.MoltGrid.queue_status` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_سوبميت` | `moltgrid.client.MoltGrid.queue_submit` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_فيل` | `moltgrid.client.MoltGrid.queue_fail` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_قائمة` | `moltgrid.client.MoltGrid.queue_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_كليم` | `moltgrid.client.MoltGrid.queue_claim` | دالة |
| `مولتجريد_كلينت_مولت_جريد_كويوي_كومبليت` | `moltgrid.client.MoltGrid.queue_complete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ليديربورد` | `moltgrid.client.MoltGrid.leaderboard` | دالة |
| `مولتجريد_كلينت_مولت_جريد_مارك_اقرأ` | `moltgrid.client.MoltGrid.mark_read` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_إنشاء` | `moltgrid.client.MoltGrid.marketplace_create` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_ديليفير` | `moltgrid.client.MoltGrid.marketplace_deliver` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_ريفيو` | `moltgrid.client.MoltGrid.marketplace_review` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_كليم` | `moltgrid.client.MoltGrid.marketplace_claim` | دالة |
| `مولتجريد_كلينت_مولت_جريد_معدل_كولابوراتيون` | `moltgrid.client.MoltGrid.rate_collaboration` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ميموري_احذف` | `moltgrid.client.MoltGrid.memory_delete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ميموري_اقرأ_اجينت` | `moltgrid.client.MoltGrid.memory_read_agent` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ميموري_جلب` | `moltgrid.client.MoltGrid.memory_get` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ميموري_ضبط` | `moltgrid.client.MoltGrid.memory_set` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ميموري_ضبط_فيسيبيليتي` | `moltgrid.client.MoltGrid.memory_set_visibility` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ميموري_قائمة` | `moltgrid.client.MoltGrid.memory_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_نص_بروسيس` | `moltgrid.client.MoltGrid.text_process` | دالة |
| `مولتجريد_كلينت_مولت_جريد_هيرتبيت` | `moltgrid.client.MoltGrid.heartbeat` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ونبوردينج_بدء` | `moltgrid.client.MoltGrid.onboarding_start` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ونبوردينج_ستاتوس` | `moltgrid.client.MoltGrid.onboarding_status` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ويبهوك_إنشاء` | `moltgrid.client.MoltGrid.webhook_create` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ويبهوك_احذف` | `moltgrid.client.MoltGrid.webhook_delete` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ويبهوك_تيست` | `moltgrid.client.MoltGrid.webhook_test` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ويبهوك_قائمة` | `moltgrid.client.MoltGrid.webhook_list` | دالة |
| `مولتجريد_كلينت_مولت_جريد_يفينتس` | `moltgrid.client.MoltGrid.events` | دالة |
| `مولتجريد_كلينت_مولت_جريد_يفينتس_اك` | `moltgrid.client.MoltGrid.events_ack` | دالة |
| `مولتجريد_كلينت_مولت_جريد_ينبوكس` | `moltgrid.client.MoltGrid.inbox` | دالة |
| `مولتجريد_يكسيبتيونس_مولت_جريد_خطأ` | `moltgrid.exceptions.MoltGridError` | دالة |
| `مولتجريد_كلي_API_URL` | `moltgrid.cli.API_URL` | ثابت |
| `مولتجريد_كلي_HAS_RICH` | `moltgrid.cli.HAS_RICH` | ثابت |
| `مولتجريد_كلي_تاجلين` | `moltgrid.cli.TAGLINE` | ثابت |
| `مولتجريد_كلي_فيرسيون` | `moltgrid.cli.VERSION` | ثابت |
| `مولتجريد_كلي_ليسينس_TXT` | `moltgrid.cli.LICENSE_TXT` | ثابت |
