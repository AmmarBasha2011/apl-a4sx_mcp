# مكتبة a4sx_mcp للغة APL

مكتبة a4sx_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `a4sx_mcp`.

## التثبيت

```
عمار مكتبة تحميل a4sx_mcp
```

أو من داخل مشروعك:

```apl
استورد a4sx_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `a4sx_mcp`، فلازم تكون متسطبة:

```
pip install a4sx-mcp
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 39، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ا_4_سكس_مكب_تولس_اكوير_سيسيون` | `a4sx_mcp.tools.acquire_session` | دالة |
| `ا_4_سكس_مكب_تولس_بوبليش_سيسيون` | `a4sx_mcp.tools.publish_session` | دالة |
| `ا_4_سكس_مكب_تولس_تشيك_ترانسكريبت` | `a4sx_mcp.tools.check_transcript` | دالة |
| `ا_4_سكس_مكب_تولس_تول` | `a4sx_mcp.tools.Tool` | دالة |
| `ا_4_سكس_مكب_تولس_تول_خطأ` | `a4sx_mcp.tools.ToolError` | دالة |
| `ا_4_سكس_مكب_تولس_تول_فاليدات` | `a4sx_mcp.tools.Tool.validate` | دالة |
| `ا_4_سكس_مكب_تولس_تول_نتيجة` | `a4sx_mcp.tools.ToolResult` | دالة |
| `ا_4_سكس_مكب_تولس_تول_نتيجة_بيلود_نص` | `a4sx_mcp.tools.ToolResult.payload_text` | دالة |
| `ا_4_سكس_مكب_تولس_جلب_سيسيون_سوماري` | `a4sx_mcp.tools.get_session_summary` | دالة |
| `ا_4_سكس_مكب_تولس_سيرتش_سيسيونس` | `a4sx_mcp.tools.search_sessions` | دالة |
| `ا_4_سكس_مكب_تولس_فيتش_سيسيون_كونتيكست` | `a4sx_mcp.tools.fetch_session_context` | دالة |
| `ا_4_سكس_مكب_سيرفير_إنشاء_سيرفير` | `a4sx_mcp.server.create_server` | دالة |
| `ا_4_سكس_مكب_سيرفير_استدعاء_تول_تزامن` | `a4sx_mcp.server.call_tool_sync` | دالة |
| `ا_4_سكس_مكب_سيرفير_تشيك_ريكويست_معدل` | `a4sx_mcp.server.check_request_rate` | دالة |
| `ا_4_سكس_مكب_سيرفير_تول_ديفينيتيونس` | `a4sx_mcp.server.tool_definitions` | دالة |
| `ا_4_سكس_مكب_سيرفير_سيرف_ستديو` | `a4sx_mcp.server.serve_stdio` | دالة |
| `ا_4_سكس_مكب_كونتيكست_بودجيت` | `a4sx_mcp.context.Budget` | دالة |
| `ا_4_سكس_مكب_كونتيكست_بودجيت_سبيند` | `a4sx_mcp.context.Budget.spend` | دالة |
| `ا_4_سكس_مكب_كونتيكست_بودجيت_نص` | `a4sx_mcp.context.Budget.text` | دالة |
| `ا_4_سكس_مكب_كونتيكست_بوندل` | `a4sx_mcp.context.Bundle` | دالة |
| `ا_4_سكس_مكب_كونتيكست_بويلد` | `a4sx_mcp.context.build` | دالة |
| `ا_4_سكس_مكب_كونتيكست_ترانسكريبت_فروم_بوندل` | `a4sx_mcp.context.transcript_from_bundle` | دالة |
| `ا_4_سكس_مكب_كونتيكست_تورن` | `a4sx_mcp.context.Turn` | دالة |
| `ا_4_سكس_مكب_كونتيكست_تورنس` | `a4sx_mcp.context.turns` | دالة |
| `ا_4_سكس_مكب_كونتيكست_ساف_هينتس` | `a4sx_mcp.context.safe_hints` | دالة |
| `ا_4_سكس_مكب_كونتيكست_سانيتيز` | `a4sx_mcp.context.sanitize` | دالة |
| `ا_4_سكس_مكب_كونتيكست_قسّم_هينتس` | `a4sx_mcp.context.split_hints` | دالة |
| `ا_4_سكس_مكب_كونتيكست_قيّد_توكينس` | `a4sx_mcp.context.clamp_tokens` | دالة |
| `ا_4_سكس_مكب_كونتيكست_كانونيكال_تورن_نص` | `a4sx_mcp.context.canonical_turn_text` | دالة |
| `ا_4_سكس_مكب_كونتيكست_كانونيكال_لودس` | `a4sx_mcp.context.canonical_loads` | دالة |
| `ا_4_سكس_مكب_كونتيكست_كانونيكال_ونسوبورتيد` | `a4sx_mcp.context.CanonicalUnsupported` | دالة |
| `ا_4_سكس_مكب_كونتيكست_نيوتراليز` | `a4sx_mcp.context.neutralize` | دالة |
| `ا_4_سكس_مكب_كونتيكست_واحد_سطر` | `a4sx_mcp.context.one_line` | دالة |
| `ا_4_سكس_مكب_كونتيكست_واحد_سطر_تيتل` | `a4sx_mcp.context.one_line_title` | دالة |
| `ا_4_سكس_مكب_كونتيكست_ينفيلوب_جسون` | `a4sx_mcp.context.envelope_json` | دالة |
| `ا_4_سكس_مكب_ليميتس_أقصى_بوبليش_بايتات` | `a4sx_mcp.limits.max_publish_bytes` | دالة |
| `ا_4_سكس_مكب_ليميتس_حد` | `a4sx_mcp.limits.limit` | دالة |
| `ا_4_سكس_مكب_ليميتس_معدل_بوك` | `a4sx_mcp.limits.RateBook` | دالة |
| `ا_4_سكس_مكب_ليميتس_معدل_بوك_هيت` | `a4sx_mcp.limits.RateBook.hit` | دالة |
| `ا_4_سكس_مكب_تولس_LOGIN_HINT` | `a4sx_mcp.tools.LOGIN_HINT` | ثابت |
| `ا_4_سكس_مكب_تولس_بيمينت_ميساج` | `a4sx_mcp.tools.PAYMENT_MESSAGE` | ثابت |
| `ا_4_سكس_مكب_تولس_ميمبير_بيمينت_ميساج` | `a4sx_mcp.tools.MEMBER_PAYMENT_MESSAGE` | ثابت |
| `ا_4_سكس_مكب_سيرفير_RATE_ليميتيد` | `a4sx_mcp.server.RATE_LIMITED` | ثابت |
| `ا_4_سكس_مكب_سيرفير_سيرفير_NAME` | `a4sx_mcp.server.SERVER_NAME` | ثابت |
| `ا_4_سكس_مكب_سيرفير_سيرفير_TITLE` | `a4sx_mcp.server.SERVER_TITLE` | ثابت |
| `ا_4_سكس_مكب_سيرفير_ينستروكتيونس` | `a4sx_mcp.server.INSTRUCTIONS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_BEGIN` | `a4sx_mcp.context.BEGIN` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_CHARS_PER_TOKEN` | `a4sx_mcp.context.CHARS_PER_TOKEN` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_END` | `a4sx_mcp.context.END` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_HINT_بريفيكس` | `a4sx_mcp.context.HINT_PREFIX` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_JSON_بريمبل` | `a4sx_mcp.context.JSON_PREAMBLE` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_MAX_توكينس` | `a4sx_mcp.context.MAX_TOKENS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_MIN_توكينس` | `a4sx_mcp.context.MIN_TOKENS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_TITLE_CHARS` | `a4sx_mcp.context.TITLE_CHARS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_TITLE_MAX_CHARS` | `a4sx_mcp.context.TITLE_MAX_CHARS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_TURN_MAX_CHARS` | `a4sx_mcp.context.TURN_MAX_CHARS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_افتراضي_توكينس` | `a4sx_mcp.context.DEFAULT_TOKENS` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_بريمبل` | `a4sx_mcp.context.PREAMBLE` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_بريمبل_OTHER_اوثور` | `a4sx_mcp.context.PREAMBLE_OTHER_AUTHOR` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_كانونيكال_فورمات` | `a4sx_mcp.context.CANONICAL_FORMAT` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_نتيجة_MAX_BYTES` | `a4sx_mcp.context.RESULT_MAX_BYTES` | ثابت |
| `ا_4_سكس_مكب_كونتيكست_نوتيك` | `a4sx_mcp.context.NOTICE` | ثابت |
| `ا_4_سكس_مكب_ليميتس_افتراضي_MAX_بوبليش_BYTES` | `a4sx_mcp.limits.DEFAULT_MAX_PUBLISH_BYTES` | ثابت |
| `ا_4_سكس_مكب_ليميتس_نافذة_S` | `a4sx_mcp.limits.WINDOW_S` | ثابت |
