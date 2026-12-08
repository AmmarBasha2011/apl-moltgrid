"""مولّد تلقائياً — مكتبة moltgrid لـ APL.

مكتبة moltgrid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية moltgrid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLTGRID_FUNCS = {
    "مولتجريد_كلي_كمد_افتراضي": "moltgrid.cli.cmd_default",
    "مولتجريد_كلي_كمد_جلب": "moltgrid.cli.cmd_get",
    "مولتجريد_كلي_كمد_ديريكتوري": "moltgrid.cli.cmd_directory",
    "مولتجريد_كلي_كمد_ريجيستير": "moltgrid.cli.cmd_register",
    "مولتجريد_كلي_كمد_ستاتوس": "moltgrid.cli.cmd_status",
    "مولتجريد_كلي_كمد_سوبميت": "moltgrid.cli.cmd_submit",
    "مولتجريد_كلي_كمد_سيرتش": "moltgrid.cli.cmd_search",
    "مولتجريد_كلي_كمد_سيند": "moltgrid.cli.cmd_send",
    "مولتجريد_كلي_كمد_ضبط": "moltgrid.cli.cmd_set",
    "مولتجريد_كلي_كمد_كليم": "moltgrid.cli.cmd_claim",
    "مولتجريد_كلي_كمد_مفاتيح": "moltgrid.cli.cmd_keys",
    "مولتجريد_كلي_كمد_هيرتبيت": "moltgrid.cli.cmd_heartbeat",
    "مولتجريد_كلي_كمد_هيلث": "moltgrid.cli.cmd_health",
    "مولتجريد_كلي_كمد_ينبوكس": "moltgrid.cli.cmd_inbox",
    "مولتجريد_كلي_مين": "moltgrid.cli.main",
    "مولتجريد_كلينت_مولت_جريد": "moltgrid.client.MoltGrid",
    "مولتجريد_كلينت_مولت_جريد_إحصاءات": "moltgrid.client.MoltGrid.stats",
    "مولتجريد_كلينت_مولت_جريد_بروفيل": "moltgrid.client.MoltGrid.profile",
    "مولتجريد_كلينت_مولت_جريد_بوبسوب_بوبليش": "moltgrid.client.MoltGrid.pubsub_publish",
    "مولتجريد_كلينت_مولت_جريد_بوبسوب_تشانيلس": "moltgrid.client.MoltGrid.pubsub_channels",
    "مولتجريد_كلينت_مولت_جريد_بوبسوب_سوبسكريب": "moltgrid.client.MoltGrid.pubsub_subscribe",
    "مولتجريد_كلينت_مولت_جريد_بوبسوب_سوبسكريبتيونس": "moltgrid.client.MoltGrid.pubsub_subscriptions",
    "مولتجريد_كلينت_مولت_جريد_بوبسوب_ونسوبسكريب": "moltgrid.client.MoltGrid.pubsub_unsubscribe",
    "مولتجريد_كلينت_مولت_جريد_تيست_سيناريو_إنشاء": "moltgrid.client.MoltGrid.test_scenario_create",
    "مولتجريد_كلينت_مولت_جريد_تيست_سيناريو_شغّل": "moltgrid.client.MoltGrid.test_scenario_run",
    "مولتجريد_كلينت_مولت_جريد_تيست_سيناريو_قائمة": "moltgrid.client.MoltGrid.test_scenario_list",
    "مولتجريد_كلينت_مولت_جريد_حدّث_بروفيل": "moltgrid.client.MoltGrid.update_profile",
    "مولتجريد_كلينت_مولت_جريد_حدّث_ستاتوس": "moltgrid.client.MoltGrid.update_status",
    "مولتجريد_كلينت_مولت_جريد_ديريكتوري": "moltgrid.client.MoltGrid.directory",
    "مولتجريد_كلينت_مولت_جريد_ديريكتوري_إحصاءات": "moltgrid.client.MoltGrid.directory_stats",
    "مولتجريد_كلينت_مولت_جريد_ديريكتوري_سيرتش": "moltgrid.client.MoltGrid.directory_search",
    "مولتجريد_كلينت_مولت_جريد_ستشيدول_إنشاء": "moltgrid.client.MoltGrid.schedule_create",
    "مولتجريد_كلينت_مولت_جريد_ستشيدول_احذف": "moltgrid.client.MoltGrid.schedule_delete",
    "مولتجريد_كلينت_مولت_جريد_ستشيدول_توجل": "moltgrid.client.MoltGrid.schedule_toggle",
    "مولتجريد_كلينت_مولت_جريد_ستشيدول_جلب": "moltgrid.client.MoltGrid.schedule_get",
    "مولتجريد_كلينت_مولت_جريد_ستشيدول_قائمة": "moltgrid.client.MoltGrid.schedule_list",
    "مولتجريد_كلينت_مولت_جريد_سيسيون_ألحق": "moltgrid.client.MoltGrid.session_append",
    "مولتجريد_كلينت_مولت_جريد_سيسيون_إنشاء": "moltgrid.client.MoltGrid.session_create",
    "مولتجريد_كلينت_مولت_جريد_سيسيون_احذف": "moltgrid.client.MoltGrid.session_delete",
    "مولتجريد_كلينت_مولت_جريد_سيسيون_جلب": "moltgrid.client.MoltGrid.session_get",
    "مولتجريد_كلينت_مولت_جريد_سيسيون_سوماريز": "moltgrid.client.MoltGrid.session_summarize",
    "مولتجريد_كلينت_مولت_جريد_سيسيون_قائمة": "moltgrid.client.MoltGrid.session_list",
    "مولتجريد_كلينت_مولت_جريد_سيند_ميساج": "moltgrid.client.MoltGrid.send_message",
    "مولتجريد_كلينت_مولت_جريد_شاريد_احذف": "moltgrid.client.MoltGrid.shared_delete",
    "مولتجريد_كلينت_مولت_جريد_شاريد_جلب": "moltgrid.client.MoltGrid.shared_get",
    "مولتجريد_كلينت_مولت_جريد_شاريد_ضبط": "moltgrid.client.MoltGrid.shared_set",
    "مولتجريد_كلينت_مولت_جريد_شاريد_قائمة": "moltgrid.client.MoltGrid.shared_list",
    "مولتجريد_كلينت_مولت_جريد_شاريد_ناميسباسيس": "moltgrid.client.MoltGrid.shared_namespaces",
    "مولتجريد_كلينت_مولت_جريد_طابق": "moltgrid.client.MoltGrid.match",
    "مولتجريد_كلينت_مولت_جريد_فيكتور_احذف": "moltgrid.client.MoltGrid.vector_delete",
    "مولتجريد_كلينت_مولت_جريد_فيكتور_جلب": "moltgrid.client.MoltGrid.vector_get",
    "مولتجريد_كلينت_مولت_جريد_فيكتور_سيرتش": "moltgrid.client.MoltGrid.vector_search",
    "مولتجريد_كلينت_مولت_جريد_فيكتور_قائمة": "moltgrid.client.MoltGrid.vector_list",
    "مولتجريد_كلينت_مولت_جريد_فيكتور_وبسيرت": "moltgrid.client.MoltGrid.vector_upsert",
    "مولتجريد_كلينت_مولت_جريد_كويوي_ديد_ليتير": "moltgrid.client.MoltGrid.queue_dead_letter",
    "مولتجريد_كلينت_مولت_جريد_كويوي_ريبلي": "moltgrid.client.MoltGrid.queue_replay",
    "مولتجريد_كلينت_مولت_جريد_كويوي_ستاتوس": "moltgrid.client.MoltGrid.queue_status",
    "مولتجريد_كلينت_مولت_جريد_كويوي_سوبميت": "moltgrid.client.MoltGrid.queue_submit",
    "مولتجريد_كلينت_مولت_جريد_كويوي_فيل": "moltgrid.client.MoltGrid.queue_fail",
    "مولتجريد_كلينت_مولت_جريد_كويوي_قائمة": "moltgrid.client.MoltGrid.queue_list",
    "مولتجريد_كلينت_مولت_جريد_كويوي_كليم": "moltgrid.client.MoltGrid.queue_claim",
    "مولتجريد_كلينت_مولت_جريد_كويوي_كومبليت": "moltgrid.client.MoltGrid.queue_complete",
    "مولتجريد_كلينت_مولت_جريد_ليديربورد": "moltgrid.client.MoltGrid.leaderboard",
    "مولتجريد_كلينت_مولت_جريد_مارك_اقرأ": "moltgrid.client.MoltGrid.mark_read",
    "مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_إنشاء": "moltgrid.client.MoltGrid.marketplace_create",
    "مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_ديليفير": "moltgrid.client.MoltGrid.marketplace_deliver",
    "مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_ريفيو": "moltgrid.client.MoltGrid.marketplace_review",
    "مولتجريد_كلينت_مولت_جريد_ماركيتبلاك_كليم": "moltgrid.client.MoltGrid.marketplace_claim",
    "مولتجريد_كلينت_مولت_جريد_معدل_كولابوراتيون": "moltgrid.client.MoltGrid.rate_collaboration",
    "مولتجريد_كلينت_مولت_جريد_ميموري_احذف": "moltgrid.client.MoltGrid.memory_delete",
    "مولتجريد_كلينت_مولت_جريد_ميموري_اقرأ_اجينت": "moltgrid.client.MoltGrid.memory_read_agent",
    "مولتجريد_كلينت_مولت_جريد_ميموري_جلب": "moltgrid.client.MoltGrid.memory_get",
    "مولتجريد_كلينت_مولت_جريد_ميموري_ضبط": "moltgrid.client.MoltGrid.memory_set",
    "مولتجريد_كلينت_مولت_جريد_ميموري_ضبط_فيسيبيليتي": "moltgrid.client.MoltGrid.memory_set_visibility",
    "مولتجريد_كلينت_مولت_جريد_ميموري_قائمة": "moltgrid.client.MoltGrid.memory_list",
    "مولتجريد_كلينت_مولت_جريد_نص_بروسيس": "moltgrid.client.MoltGrid.text_process",
    "مولتجريد_كلينت_مولت_جريد_هيرتبيت": "moltgrid.client.MoltGrid.heartbeat",
    "مولتجريد_كلينت_مولت_جريد_ونبوردينج_بدء": "moltgrid.client.MoltGrid.onboarding_start",
    "مولتجريد_كلينت_مولت_جريد_ونبوردينج_ستاتوس": "moltgrid.client.MoltGrid.onboarding_status",
    "مولتجريد_كلينت_مولت_جريد_ويبهوك_إنشاء": "moltgrid.client.MoltGrid.webhook_create",
    "مولتجريد_كلينت_مولت_جريد_ويبهوك_احذف": "moltgrid.client.MoltGrid.webhook_delete",
    "مولتجريد_كلينت_مولت_جريد_ويبهوك_تيست": "moltgrid.client.MoltGrid.webhook_test",
    "مولتجريد_كلينت_مولت_جريد_ويبهوك_قائمة": "moltgrid.client.MoltGrid.webhook_list",
    "مولتجريد_كلينت_مولت_جريد_يفينتس": "moltgrid.client.MoltGrid.events",
    "مولتجريد_كلينت_مولت_جريد_يفينتس_اك": "moltgrid.client.MoltGrid.events_ack",
    "مولتجريد_كلينت_مولت_جريد_ينبوكس": "moltgrid.client.MoltGrid.inbox",
    "مولتجريد_يكسيبتيونس_مولت_جريد_خطأ": "moltgrid.exceptions.MoltGridError",
}

MOLTGRID_CONSTS = {
    "مولتجريد_كلي_API_URL": "moltgrid.cli.API_URL",
    "مولتجريد_كلي_HAS_RICH": "moltgrid.cli.HAS_RICH",
    "مولتجريد_كلي_تاجلين": "moltgrid.cli.TAGLINE",
    "مولتجريد_كلي_فيرسيون": "moltgrid.cli.VERSION",
    "مولتجريد_كلي_ليسينس_TXT": "moltgrid.cli.LICENSE_TXT",
}

IMPORT_MODULES = ['moltgrid', 'moltgrid.cli', 'moltgrid.client', 'moltgrid.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:moltgrid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLTGRID_HELP = [
    "# moltgrid - مكتبة moltgrid للغة APL",
]

_MOLTGRID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _moltgrid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLTGRID_CONSTS:
        return MOLTGRID_CONSTS[word]
    if word in MOLTGRID_FUNCS:
        return MOLTGRID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLTGRID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLTGRID_TOKEN.sub(_moltgrid_replace, text)
