"""مولّد تلقائياً — مكتبة errfriendly لـ APL.

مكتبة errfriendly للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية errfriendly، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ERRFRIENDLY_FUNCS = {
    "يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير": "errfriendly.exception_graph.ExceptionChainAnalyzer",
    "يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير_اناليز": "errfriendly.exception_graph.ExceptionChainAnalyzer.analyze",
    "يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير_جينيرات_فيكس_ستراتيجي": "errfriendly.exception_graph.ExceptionChainAnalyzer.generate_fix_strategy",
    "يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير_جينيرات_ناراتيف": "errfriendly.exception_graph.ExceptionChainAnalyzer.generate_narrative",
    "يرفريندلي_اوديت_ديسابل_اوديت": "errfriendly.audit.disable_audit",
    "يرفريندلي_اوديت_ينابل_اوديت": "errfriendly.audit.enable_audit",
    "يرفريندلي_كونتيكست_كوليكتور_كونتيكست_كوليكتور": "errfriendly.context_collector.ContextCollector",
    "يرفريندلي_كونتيكست_كوليكتور_كونتيكست_كوليكتور_كوليكت": "errfriendly.context_collector.ContextCollector.collect",
    "يرفريندلي_موديلس_AI_باكيند": "errfriendly.models.AIBackend",
    "يرفريندلي_موديلس_AI_يكسبلاناتيون": "errfriendly.models.AIExplanation",
    "يرفريندلي_موديلس_AI_يكسبلاناتيون_فورمات_ماركدون": "errfriendly.models.AIExplanation.format_markdown",
    "يرفريندلي_موديلس_إعداد": "errfriendly.models.Config",
    "يرفريندلي_موديلس_إعداد_إلى_قاموس": "errfriendly.models.Config.to_dict",
    "يرفريندلي_موديلس_إعداد_فروم_قاموس": "errfriendly.models.Config.from_dict",
    "يرفريندلي_موديلس_استثناء_سلسلة": "errfriendly.models.ExceptionChain",
    "يرفريندلي_موديلس_بريفاسي_نمط": "errfriendly.models.PrivacyMode",
    "يرفريندلي_موديلس_خطأ_كونتيكست": "errfriendly.models.ErrorContext",
    "يرفريندلي_موديلس_خطأ_كونتيكست_إلى_برومبت_كونتيكست": "errfriendly.models.ErrorContext.to_prompt_context",
    "يرفريندلي_موديلس_سلسلة_لينك": "errfriendly.models.ChainLink",
    "يرفريندلي_موديلس_فرام_معلومات": "errfriendly.models.FrameInfo",
    "يرفريندلي_موديلس_يكسبلاناتيون_ستيل": "errfriendly.models.ExplanationStyle",
    "يرفريندلي_موديلس_يكسبلين_ديبث": "errfriendly.models.ExplainDepth",
    "يرفريندلي_ميساجيس_جلب_فريندلي_ميساج": "errfriendly.messages.get_friendly_message",
    "يرفريندلي_ميساجيس_جلب_فريندلي_وارنينج": "errfriendly.messages.get_friendly_warning",
    "يرفريندلي_ميساجيس_فورمات_وارنينج": "errfriendly.messages.format_warning",
    "يرفريندلي_هاندلير_جلب_إعداد": "errfriendly.handler.get_config",
    "يرفريندلي_هاندلير_ديسابل_ي": "errfriendly.handler.disable_ai",
    "يرفريندلي_هاندلير_كونفيجور": "errfriendly.handler.configure",
    "يرفريندلي_هاندلير_هل_ينستاليد": "errfriendly.handler.is_installed",
    "يرفريندلي_هاندلير_ونينستال": "errfriendly.handler.uninstall",
    "يرفريندلي_هاندلير_ينابل_ي": "errfriendly.handler.enable_ai",
    "يرفريندلي_هاندلير_ينستال": "errfriendly.handler.install",
    "يرفريندلي_وارنينج_هاندلير_ديسابل_وارنينجس": "errfriendly.warning_handler.disable_warnings",
    "يرفريندلي_وارنينج_هاندلير_ينابل_وارنينجس": "errfriendly.warning_handler.enable_warnings",
    "يرفريندلي_ي_يكسبلينير_AI_باكيند_أساس": "errfriendly.ai_explainer.AIBackendBase",
    "يرفريندلي_ي_يكسبلينير_AI_باكيند_أساس_جينيرات": "errfriendly.ai_explainer.AIBackendBase.generate",
    "يرفريندلي_ي_يكسبلينير_AI_باكيند_أساس_هل_افيلابل": "errfriendly.ai_explainer.AIBackendBase.is_available",
    "يرفريندلي_ي_يكسبلينير_AI_يكسبلينير": "errfriendly.ai_explainer.AIExplainer",
    "يرفريندلي_ي_يكسبلينير_AI_يكسبلينير_امسح_ذاكرة_مؤقتة": "errfriendly.ai_explainer.AIExplainer.clear_cache",
    "يرفريندلي_ي_يكسبلينير_AI_يكسبلينير_يكسبلين": "errfriendly.ai_explainer.AIExplainer.explain",
    "يرفريندلي_ي_يكسبلينير_افتح_AI_باكيند": "errfriendly.ai_explainer.OpenAIBackend",
    "يرفريندلي_ي_يكسبلينير_افتح_AI_باكيند_جينيرات": "errfriendly.ai_explainer.OpenAIBackend.generate",
    "يرفريندلي_ي_يكسبلينير_افتح_AI_باكيند_هل_افيلابل": "errfriendly.ai_explainer.OpenAIBackend.is_available",
    "يرفريندلي_ي_يكسبلينير_انثروبيك_باكيند": "errfriendly.ai_explainer.AnthropicBackend",
    "يرفريندلي_ي_يكسبلينير_انثروبيك_باكيند_جينيرات": "errfriendly.ai_explainer.AnthropicBackend.generate",
    "يرفريندلي_ي_يكسبلينير_انثروبيك_باكيند_هل_افيلابل": "errfriendly.ai_explainer.AnthropicBackend.is_available",
    "يرفريندلي_ي_يكسبلينير_جيميني_باكيند": "errfriendly.ai_explainer.GeminiBackend",
    "يرفريندلي_ي_يكسبلينير_جيميني_باكيند_جينيرات": "errfriendly.ai_explainer.GeminiBackend.generate",
    "يرفريندلي_ي_يكسبلينير_جيميني_باكيند_هل_افيلابل": "errfriendly.ai_explainer.GeminiBackend.is_available",
    "يرفريندلي_ي_يكسبلينير_ديب_ابحث_باكيند": "errfriendly.ai_explainer.DeepSeekBackend",
    "يرفريندلي_ي_يكسبلينير_ديب_ابحث_باكيند_جينيرات": "errfriendly.ai_explainer.DeepSeekBackend.generate",
    "يرفريندلي_ي_يكسبلينير_ديب_ابحث_باكيند_هل_افيلابل": "errfriendly.ai_explainer.DeepSeekBackend.is_available",
    "يرفريندلي_ي_يكسبلينير_ولاما_باكيند": "errfriendly.ai_explainer.OllamaBackend",
    "يرفريندلي_ي_يكسبلينير_ولاما_باكيند_جينيرات": "errfriendly.ai_explainer.OllamaBackend.generate",
    "يرفريندلي_ي_يكسبلينير_ولاما_باكيند_هل_افيلابل": "errfriendly.ai_explainer.OllamaBackend.is_available",
}

ERRFRIENDLY_CONSTS = {
    "يرفريندلي_ي_يكسبلينير_سيستيم_برومبت": "errfriendly.ai_explainer.SYSTEM_PROMPT",
}

IMPORT_MODULES = ['errfriendly', 'errfriendly.ai_explainer', 'errfriendly.audit', 'errfriendly.context_collector', 'errfriendly.exception_graph', 'errfriendly.handler', 'errfriendly.messages', 'errfriendly.models', 'errfriendly.warning_handler']
IMPORT_CHECK = r"(?<![\w.])(?:errfriendly)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ERRFRIENDLY_HELP = [
    "# errfriendly - مكتبة errfriendly للغة APL",
]

_ERRFRIENDLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _errfriendly_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ERRFRIENDLY_CONSTS:
        return ERRFRIENDLY_CONSTS[word]
    if word in ERRFRIENDLY_FUNCS:
        return ERRFRIENDLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ERRFRIENDLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ERRFRIENDLY_TOKEN.sub(_errfriendly_replace, text)
