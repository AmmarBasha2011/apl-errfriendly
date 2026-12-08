# مكتبة errfriendly للغة APL

مكتبة errfriendly للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `errfriendly`.

## التثبيت

```
عمار مكتبة تحميل errfriendly
```

أو من داخل مشروعك:

```apl
استورد errfriendly
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `errfriendly`، فلازم تكون متسطبة:

```
pip install errfriendly
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 55، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير` | `errfriendly.exception_graph.ExceptionChainAnalyzer` | دالة |
| `يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير_اناليز` | `errfriendly.exception_graph.ExceptionChainAnalyzer.analyze` | دالة |
| `يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير_جينيرات_فيكس_ستراتيجي` | `errfriendly.exception_graph.ExceptionChainAnalyzer.generate_fix_strategy` | دالة |
| `يرفريندلي_استثناء_جراف_استثناء_سلسلة_اناليزير_جينيرات_ناراتيف` | `errfriendly.exception_graph.ExceptionChainAnalyzer.generate_narrative` | دالة |
| `يرفريندلي_اوديت_ديسابل_اوديت` | `errfriendly.audit.disable_audit` | دالة |
| `يرفريندلي_اوديت_ينابل_اوديت` | `errfriendly.audit.enable_audit` | دالة |
| `يرفريندلي_كونتيكست_كوليكتور_كونتيكست_كوليكتور` | `errfriendly.context_collector.ContextCollector` | دالة |
| `يرفريندلي_كونتيكست_كوليكتور_كونتيكست_كوليكتور_كوليكت` | `errfriendly.context_collector.ContextCollector.collect` | دالة |
| `يرفريندلي_موديلس_AI_باكيند` | `errfriendly.models.AIBackend` | دالة |
| `يرفريندلي_موديلس_AI_يكسبلاناتيون` | `errfriendly.models.AIExplanation` | دالة |
| `يرفريندلي_موديلس_AI_يكسبلاناتيون_فورمات_ماركدون` | `errfriendly.models.AIExplanation.format_markdown` | دالة |
| `يرفريندلي_موديلس_إعداد` | `errfriendly.models.Config` | دالة |
| `يرفريندلي_موديلس_إعداد_إلى_قاموس` | `errfriendly.models.Config.to_dict` | دالة |
| `يرفريندلي_موديلس_إعداد_فروم_قاموس` | `errfriendly.models.Config.from_dict` | دالة |
| `يرفريندلي_موديلس_استثناء_سلسلة` | `errfriendly.models.ExceptionChain` | دالة |
| `يرفريندلي_موديلس_بريفاسي_نمط` | `errfriendly.models.PrivacyMode` | دالة |
| `يرفريندلي_موديلس_خطأ_كونتيكست` | `errfriendly.models.ErrorContext` | دالة |
| `يرفريندلي_موديلس_خطأ_كونتيكست_إلى_برومبت_كونتيكست` | `errfriendly.models.ErrorContext.to_prompt_context` | دالة |
| `يرفريندلي_موديلس_سلسلة_لينك` | `errfriendly.models.ChainLink` | دالة |
| `يرفريندلي_موديلس_فرام_معلومات` | `errfriendly.models.FrameInfo` | دالة |
| `يرفريندلي_موديلس_يكسبلاناتيون_ستيل` | `errfriendly.models.ExplanationStyle` | دالة |
| `يرفريندلي_موديلس_يكسبلين_ديبث` | `errfriendly.models.ExplainDepth` | دالة |
| `يرفريندلي_ميساجيس_جلب_فريندلي_ميساج` | `errfriendly.messages.get_friendly_message` | دالة |
| `يرفريندلي_ميساجيس_جلب_فريندلي_وارنينج` | `errfriendly.messages.get_friendly_warning` | دالة |
| `يرفريندلي_ميساجيس_فورمات_وارنينج` | `errfriendly.messages.format_warning` | دالة |
| `يرفريندلي_هاندلير_جلب_إعداد` | `errfriendly.handler.get_config` | دالة |
| `يرفريندلي_هاندلير_ديسابل_ي` | `errfriendly.handler.disable_ai` | دالة |
| `يرفريندلي_هاندلير_كونفيجور` | `errfriendly.handler.configure` | دالة |
| `يرفريندلي_هاندلير_هل_ينستاليد` | `errfriendly.handler.is_installed` | دالة |
| `يرفريندلي_هاندلير_ونينستال` | `errfriendly.handler.uninstall` | دالة |
| `يرفريندلي_هاندلير_ينابل_ي` | `errfriendly.handler.enable_ai` | دالة |
| `يرفريندلي_هاندلير_ينستال` | `errfriendly.handler.install` | دالة |
| `يرفريندلي_وارنينج_هاندلير_ديسابل_وارنينجس` | `errfriendly.warning_handler.disable_warnings` | دالة |
| `يرفريندلي_وارنينج_هاندلير_ينابل_وارنينجس` | `errfriendly.warning_handler.enable_warnings` | دالة |
| `يرفريندلي_ي_يكسبلينير_AI_باكيند_أساس` | `errfriendly.ai_explainer.AIBackendBase` | دالة |
| `يرفريندلي_ي_يكسبلينير_AI_باكيند_أساس_جينيرات` | `errfriendly.ai_explainer.AIBackendBase.generate` | دالة |
| `يرفريندلي_ي_يكسبلينير_AI_باكيند_أساس_هل_افيلابل` | `errfriendly.ai_explainer.AIBackendBase.is_available` | دالة |
| `يرفريندلي_ي_يكسبلينير_AI_يكسبلينير` | `errfriendly.ai_explainer.AIExplainer` | دالة |
| `يرفريندلي_ي_يكسبلينير_AI_يكسبلينير_امسح_ذاكرة_مؤقتة` | `errfriendly.ai_explainer.AIExplainer.clear_cache` | دالة |
| `يرفريندلي_ي_يكسبلينير_AI_يكسبلينير_يكسبلين` | `errfriendly.ai_explainer.AIExplainer.explain` | دالة |
| `يرفريندلي_ي_يكسبلينير_افتح_AI_باكيند` | `errfriendly.ai_explainer.OpenAIBackend` | دالة |
| `يرفريندلي_ي_يكسبلينير_افتح_AI_باكيند_جينيرات` | `errfriendly.ai_explainer.OpenAIBackend.generate` | دالة |
| `يرفريندلي_ي_يكسبلينير_افتح_AI_باكيند_هل_افيلابل` | `errfriendly.ai_explainer.OpenAIBackend.is_available` | دالة |
| `يرفريندلي_ي_يكسبلينير_انثروبيك_باكيند` | `errfriendly.ai_explainer.AnthropicBackend` | دالة |
| `يرفريندلي_ي_يكسبلينير_انثروبيك_باكيند_جينيرات` | `errfriendly.ai_explainer.AnthropicBackend.generate` | دالة |
| `يرفريندلي_ي_يكسبلينير_انثروبيك_باكيند_هل_افيلابل` | `errfriendly.ai_explainer.AnthropicBackend.is_available` | دالة |
| `يرفريندلي_ي_يكسبلينير_جيميني_باكيند` | `errfriendly.ai_explainer.GeminiBackend` | دالة |
| `يرفريندلي_ي_يكسبلينير_جيميني_باكيند_جينيرات` | `errfriendly.ai_explainer.GeminiBackend.generate` | دالة |
| `يرفريندلي_ي_يكسبلينير_جيميني_باكيند_هل_افيلابل` | `errfriendly.ai_explainer.GeminiBackend.is_available` | دالة |
| `يرفريندلي_ي_يكسبلينير_ديب_ابحث_باكيند` | `errfriendly.ai_explainer.DeepSeekBackend` | دالة |
| `يرفريندلي_ي_يكسبلينير_ديب_ابحث_باكيند_جينيرات` | `errfriendly.ai_explainer.DeepSeekBackend.generate` | دالة |
| `يرفريندلي_ي_يكسبلينير_ديب_ابحث_باكيند_هل_افيلابل` | `errfriendly.ai_explainer.DeepSeekBackend.is_available` | دالة |
| `يرفريندلي_ي_يكسبلينير_ولاما_باكيند` | `errfriendly.ai_explainer.OllamaBackend` | دالة |
| `يرفريندلي_ي_يكسبلينير_ولاما_باكيند_جينيرات` | `errfriendly.ai_explainer.OllamaBackend.generate` | دالة |
| `يرفريندلي_ي_يكسبلينير_ولاما_باكيند_هل_افيلابل` | `errfriendly.ai_explainer.OllamaBackend.is_available` | دالة |
| `يرفريندلي_ي_يكسبلينير_سيستيم_برومبت` | `errfriendly.ai_explainer.SYSTEM_PROMPT` | ثابت |
