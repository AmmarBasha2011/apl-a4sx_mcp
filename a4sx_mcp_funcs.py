"""مولّد تلقائياً — مكتبة a4sx_mcp لـ APL.

مكتبة a4sx_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية a4sx_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

A4SX_MCP_FUNCS = {
    "ا_4_سكس_مكب_تولس_اكوير_سيسيون": "a4sx_mcp.tools.acquire_session",
    "ا_4_سكس_مكب_تولس_بوبليش_سيسيون": "a4sx_mcp.tools.publish_session",
    "ا_4_سكس_مكب_تولس_تشيك_ترانسكريبت": "a4sx_mcp.tools.check_transcript",
    "ا_4_سكس_مكب_تولس_تول": "a4sx_mcp.tools.Tool",
    "ا_4_سكس_مكب_تولس_تول_خطأ": "a4sx_mcp.tools.ToolError",
    "ا_4_سكس_مكب_تولس_تول_فاليدات": "a4sx_mcp.tools.Tool.validate",
    "ا_4_سكس_مكب_تولس_تول_نتيجة": "a4sx_mcp.tools.ToolResult",
    "ا_4_سكس_مكب_تولس_تول_نتيجة_بيلود_نص": "a4sx_mcp.tools.ToolResult.payload_text",
    "ا_4_سكس_مكب_تولس_جلب_سيسيون_سوماري": "a4sx_mcp.tools.get_session_summary",
    "ا_4_سكس_مكب_تولس_سيرتش_سيسيونس": "a4sx_mcp.tools.search_sessions",
    "ا_4_سكس_مكب_تولس_فيتش_سيسيون_كونتيكست": "a4sx_mcp.tools.fetch_session_context",
    "ا_4_سكس_مكب_سيرفير_إنشاء_سيرفير": "a4sx_mcp.server.create_server",
    "ا_4_سكس_مكب_سيرفير_استدعاء_تول_تزامن": "a4sx_mcp.server.call_tool_sync",
    "ا_4_سكس_مكب_سيرفير_تشيك_ريكويست_معدل": "a4sx_mcp.server.check_request_rate",
    "ا_4_سكس_مكب_سيرفير_تول_ديفينيتيونس": "a4sx_mcp.server.tool_definitions",
    "ا_4_سكس_مكب_سيرفير_سيرف_ستديو": "a4sx_mcp.server.serve_stdio",
    "ا_4_سكس_مكب_كونتيكست_بودجيت": "a4sx_mcp.context.Budget",
    "ا_4_سكس_مكب_كونتيكست_بودجيت_سبيند": "a4sx_mcp.context.Budget.spend",
    "ا_4_سكس_مكب_كونتيكست_بودجيت_نص": "a4sx_mcp.context.Budget.text",
    "ا_4_سكس_مكب_كونتيكست_بوندل": "a4sx_mcp.context.Bundle",
    "ا_4_سكس_مكب_كونتيكست_بويلد": "a4sx_mcp.context.build",
    "ا_4_سكس_مكب_كونتيكست_ترانسكريبت_فروم_بوندل": "a4sx_mcp.context.transcript_from_bundle",
    "ا_4_سكس_مكب_كونتيكست_تورن": "a4sx_mcp.context.Turn",
    "ا_4_سكس_مكب_كونتيكست_تورنس": "a4sx_mcp.context.turns",
    "ا_4_سكس_مكب_كونتيكست_ساف_هينتس": "a4sx_mcp.context.safe_hints",
    "ا_4_سكس_مكب_كونتيكست_سانيتيز": "a4sx_mcp.context.sanitize",
    "ا_4_سكس_مكب_كونتيكست_قسّم_هينتس": "a4sx_mcp.context.split_hints",
    "ا_4_سكس_مكب_كونتيكست_قيّد_توكينس": "a4sx_mcp.context.clamp_tokens",
    "ا_4_سكس_مكب_كونتيكست_كانونيكال_تورن_نص": "a4sx_mcp.context.canonical_turn_text",
    "ا_4_سكس_مكب_كونتيكست_كانونيكال_لودس": "a4sx_mcp.context.canonical_loads",
    "ا_4_سكس_مكب_كونتيكست_كانونيكال_ونسوبورتيد": "a4sx_mcp.context.CanonicalUnsupported",
    "ا_4_سكس_مكب_كونتيكست_نيوتراليز": "a4sx_mcp.context.neutralize",
    "ا_4_سكس_مكب_كونتيكست_واحد_سطر": "a4sx_mcp.context.one_line",
    "ا_4_سكس_مكب_كونتيكست_واحد_سطر_تيتل": "a4sx_mcp.context.one_line_title",
    "ا_4_سكس_مكب_كونتيكست_ينفيلوب_جسون": "a4sx_mcp.context.envelope_json",
    "ا_4_سكس_مكب_ليميتس_أقصى_بوبليش_بايتات": "a4sx_mcp.limits.max_publish_bytes",
    "ا_4_سكس_مكب_ليميتس_حد": "a4sx_mcp.limits.limit",
    "ا_4_سكس_مكب_ليميتس_معدل_بوك": "a4sx_mcp.limits.RateBook",
    "ا_4_سكس_مكب_ليميتس_معدل_بوك_هيت": "a4sx_mcp.limits.RateBook.hit",
}

A4SX_MCP_CONSTS = {
    "ا_4_سكس_مكب_تولس_LOGIN_HINT": "a4sx_mcp.tools.LOGIN_HINT",
    "ا_4_سكس_مكب_تولس_بيمينت_ميساج": "a4sx_mcp.tools.PAYMENT_MESSAGE",
    "ا_4_سكس_مكب_تولس_ميمبير_بيمينت_ميساج": "a4sx_mcp.tools.MEMBER_PAYMENT_MESSAGE",
    "ا_4_سكس_مكب_سيرفير_RATE_ليميتيد": "a4sx_mcp.server.RATE_LIMITED",
    "ا_4_سكس_مكب_سيرفير_سيرفير_NAME": "a4sx_mcp.server.SERVER_NAME",
    "ا_4_سكس_مكب_سيرفير_سيرفير_TITLE": "a4sx_mcp.server.SERVER_TITLE",
    "ا_4_سكس_مكب_سيرفير_ينستروكتيونس": "a4sx_mcp.server.INSTRUCTIONS",
    "ا_4_سكس_مكب_كونتيكست_BEGIN": "a4sx_mcp.context.BEGIN",
    "ا_4_سكس_مكب_كونتيكست_CHARS_PER_TOKEN": "a4sx_mcp.context.CHARS_PER_TOKEN",
    "ا_4_سكس_مكب_كونتيكست_END": "a4sx_mcp.context.END",
    "ا_4_سكس_مكب_كونتيكست_HINT_بريفيكس": "a4sx_mcp.context.HINT_PREFIX",
    "ا_4_سكس_مكب_كونتيكست_JSON_بريمبل": "a4sx_mcp.context.JSON_PREAMBLE",
    "ا_4_سكس_مكب_كونتيكست_MAX_توكينس": "a4sx_mcp.context.MAX_TOKENS",
    "ا_4_سكس_مكب_كونتيكست_MIN_توكينس": "a4sx_mcp.context.MIN_TOKENS",
    "ا_4_سكس_مكب_كونتيكست_TITLE_CHARS": "a4sx_mcp.context.TITLE_CHARS",
    "ا_4_سكس_مكب_كونتيكست_TITLE_MAX_CHARS": "a4sx_mcp.context.TITLE_MAX_CHARS",
    "ا_4_سكس_مكب_كونتيكست_TURN_MAX_CHARS": "a4sx_mcp.context.TURN_MAX_CHARS",
    "ا_4_سكس_مكب_كونتيكست_افتراضي_توكينس": "a4sx_mcp.context.DEFAULT_TOKENS",
    "ا_4_سكس_مكب_كونتيكست_بريمبل": "a4sx_mcp.context.PREAMBLE",
    "ا_4_سكس_مكب_كونتيكست_بريمبل_OTHER_اوثور": "a4sx_mcp.context.PREAMBLE_OTHER_AUTHOR",
    "ا_4_سكس_مكب_كونتيكست_كانونيكال_فورمات": "a4sx_mcp.context.CANONICAL_FORMAT",
    "ا_4_سكس_مكب_كونتيكست_نتيجة_MAX_BYTES": "a4sx_mcp.context.RESULT_MAX_BYTES",
    "ا_4_سكس_مكب_كونتيكست_نوتيك": "a4sx_mcp.context.NOTICE",
    "ا_4_سكس_مكب_ليميتس_افتراضي_MAX_بوبليش_BYTES": "a4sx_mcp.limits.DEFAULT_MAX_PUBLISH_BYTES",
    "ا_4_سكس_مكب_ليميتس_نافذة_S": "a4sx_mcp.limits.WINDOW_S",
}

IMPORT_MODULES = ['a4sx_mcp', 'a4sx_mcp.context', 'a4sx_mcp.limits', 'a4sx_mcp.server', 'a4sx_mcp.tools']
IMPORT_CHECK = r"(?<![\w.])(?:a4sx_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

A4SX_MCP_HELP = [
    "# a4sx_mcp - مكتبة a4sx_mcp للغة APL",
]

_A4SX_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _a4sx_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in A4SX_MCP_CONSTS:
        return A4SX_MCP_CONSTS[word]
    if word in A4SX_MCP_FUNCS:
        return A4SX_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def A4SX_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _A4SX_MCP_TOKEN.sub(_a4sx_mcp_replace, text)
