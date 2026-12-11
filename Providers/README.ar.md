[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# دليل مزوّدي الذكاء الاصطناعي ونماذجه

[الصفحة الرئيسية لـ NextHumanAI](../README.ar.md)

**تاريخ التحقق:** 2026-12-11. دليل أولي قابل للتوسّع وليس قائمة شاملة بكل خدمة أو إصدار. يسجّل الفئات المتاحة ولا يعني تثبيتًا أو اتصالًا أو اعتمادًا للفوترة أو منحًا للوصول أو تعليمات من المزوّد. تبقى أسماء المسارات بالإنجليزية.

- الوصول المجاني: قد تتغيّر الحدود والمناطق المؤهلة وشروط البيانات. لا يتضمن اشتراك المحادثة تلقائيًا رصيدًا لواجهة API.
- الوصول المستضاف المدفوع: راجع الخطة الرسمية وحدود الإنفاق قبل الاستخدام. لا تفترض من الدليل وجود تجربة أو رصيد مجاني أو وصول خارجي أو صلاحية.
- الأوزان المفتوحة: قد تخضع نقطة الحفظ القابلة للتنزيل لترخيص متساهل أو خاص. توافر الأوزان وحده لا يثبت انفتاح بيانات التدريب أو شيفرته أو النظام كله. التزم بإصدار النموذج المحدّد وشروطه. [تعريف الذكاء الاصطناعي مفتوح المصدر](https://opensource.org/ai/open-source-ai-definition)
- بيئة تشغيل مفتوحة المصدر: ترخيص بيئة التشغيل مستقل عن ترخيص النموذج. قد يتطلب التشغيل المحلي أجهزة وموارد. المصدر المفتوح ليس خطة تسعير لخدمة مستضافة.

الإعداد: تشير جميع المدخلات إلى تعليمات البدء المشتركة. لا يعني ذلك اتصالًا بالمزوّد أو ملفًا محفوظًا أو تثبيت برنامج. بطاقات وحدات NextLife الحالية وعددها 55 موجودة هنا: [الوحدات](../MODULES.ar.md).

## الأخلاقيات قبل العمل

فحص إلزامي قبل كل مهمة: اقرأ NextEthics وقواعد المساعدة بالذكاء الاصطناعي وصفحة الأخلاقيات للوحدة أو الدور المعني. سجّل القواعد والإصدارات التي قرأتها بالفعل. غياب قاعدة أو تعذّر قراءتها أو تعارضها لا يمنح إذنًا؛ بلّغ عن المشكلة وأوقف العمل المتأثر حتى تُحل. استخدم دليل البدء لاختيار الوحدة والتعامل مع تعذّر الوصول.

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · [قواعد المساعدة بالذكاء الاصطناعي](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md) · [دليل البدء المشترك](START.ar.md)

## بدء مهمة NextHumanAI

استخدم هذا الأمر مرة واحدة في محادثة جديدة، ثم اطلب المهمة بكلماتك. يحدّد النموذج مزوّده والوحدة المناسبة؛ لا حاجة إلى نسخ بطاقة أو أمر فرعي منفصل. [START](START.ar.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ar.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Arabic (العربية) unless I explicitly ask to switch languages.
```

[NextAgora](https://github.com/human-centered-computing/nextagora/blob/main/NextHumanAI/NextAgora/README.md)

## المساعدون المستضافون

| المدخل | المجلد | الوصول أو الترخيص | المصدر |
| --- | --- | --- | --- |
| [ChatGPT](ChatGPT/README.md) | `ChatGPT` | استخدام مجاني بحدود وخطط مدفوعة. الوصول إلى التطبيق لا يشمل استخدام واجهة API. | [المصدر الرسمي](https://chatgpt.com/pricing/) |
| [Gemini](Gemini/README.md) | `Gemini` | وصول مجاني محدود وخطط Google AI مدفوعة؛ يتوقف التوفر على الحساب والمنطقة. | [المصدر الرسمي](https://gemini.google/subscriptions/) |
| [Claude](Claude/README.md) | `Claude` | وصول مجاني محدود وخطط مدفوعة للأفراد والفرق. | [المصدر الرسمي](https://claude.com/pricing) |
| [Microsoft Copilot](MicrosoftCopilot/README.md) | `MicrosoftCopilot` | خدمة مجانية للمستهلكين؛ خيارات Microsoft 365 المدفوعة منفصلة. | [المصدر الرسمي](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| [GitHub Copilot](GitHubCopilot/README.md) | `GitHubCopilot` | خطة مجانية محدودة وخطط مدفوعة بحدود استخدام. | [المصدر الرسمي](https://github.com/features/copilot/plans) |
| [Perplexity](Perplexity/README.md) | `Perplexity` | استخدام Standard مجاني وخطط مدفوعة. لا تفترض أن الاستعلامات المتقدمة غير محدودة. | [المصدر الرسمي](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) |
| [Grok](Grok/README.md) | `Grok` | وصول محدود وخطط مدفوعة يعرضها المزوّد؛ تحقّق من واجهة الخدمة والبلد. | [المصدر الرسمي](https://x.ai/pricing) |
| [DeepSeek Chat](DeepSeekChat/README.md) | `DeepSeekChat` | وصول مجاني إلى المحادثة؛ واجهة API المحاسَبة حسب الاستخدام منتج منفصل. | [المصدر الرسمي](https://www.deepseek.com/news/deepseek-app/) |
| [Mistral Vibe (formerly Le Chat)](MistralVibe/README.md) | `MistralVibe` | دخول مجاني وخيارات مدفوعة؛ اسم التطبيق الحالي Vibe. | [المصدر الرسمي](https://mistral.ai/pricing/) |

## واجهات الاستدلال المستضافة

| المدخل | المجلد | الوصول أو الترخيص | المصدر |
| --- | --- | --- | --- |
| [OpenAI API](Inference/OpenAI/README.md) | `Inference/OpenAI` | تسعير API حسب الاستخدام؛ لا تفترض وجود رصيد مجاني أو شمول اشتراك ChatGPT له. | [المصدر الرسمي](https://openai.com/api/pricing/) |
| [Gemini API](Inference/Gemini/README.md) | `Inference/Gemini` | مستوى مجاني للنماذج المؤهلة واستخدام مدفوع. تحقّق من الحساب وشروط استخدام البيانات والحدود السارية. | [المصدر الرسمي](https://ai.google.dev/gemini-api/docs/pricing) |
| [Anthropic API](Inference/Anthropic/README.md) | `Inference/Anthropic` | أسعار حسب الاستخدام تبعًا للنموذج والميزات؛ خطط تطبيق Claude منفصلة. | [المصدر الرسمي](https://platform.claude.com/docs/en/about-claude/pricing) |
| [DeepSeek API](Inference/DeepSeek/README.md) | `Inference/DeepSeek` | تسعير حسب الاستخدام؛ المحادثة المجانية لا تعني رصيدًا لواجهة API. | [المصدر الرسمي](https://api-docs.deepseek.com/quick_start/pricing/) |
| [Mistral API](Inference/Mistral/README.md) | `Inference/Mistral` | ينشر المزوّد أسعار API؛ تحقّق من فئة الحساب أو رصيده قبل التشغيل. | [المصدر الرسمي](https://mistral.ai/pricing/) |
| [OpenRouter](Inference/OpenRouter/README.md) | `Inference/OpenRouter` | توجد مسارات مجانية محدودة للنماذج ومسارات مدفوعة منفصلة. تحقّق من المزوّد الفعلي وقواعد الاحتفاظ بالبيانات. | [المصدر الرسمي](https://openrouter.ai/pricing) |
| [Hugging Face Inference Providers](Inference/HuggingFaceInference/README.md) | `Inference/HuggingFaceInference` | يتوقف الرصيد المشمول على الخطة؛ قد تُحتسب رسوم على الاستدلال الموجّه فوق الرصيد. | [المصدر الرسمي](https://huggingface.co/docs/inference-providers/pricing) |
| [GroqCloud](Inference/GroqCloud/README.md) | `Inference/GroqCloud` | مستوى مجاني محدود المعدّل ووصول Developer مدفوع؛ راجع الحدود الحالية. | [المصدر الرسمي](https://console.groq.com/docs/billing-faqs) |
| [Together AI](Inference/TogetherAI/README.md) | `Inference/TogetherAI` | احسبه ضمن الميزانية كخدمة مدفوعة حسب الاستخدام، ما لم تتحقّق من رصيد الحساب الحالي. | [المصدر الرسمي](https://www.together.ai/pricing) |
| [Fireworks AI](Inference/FireworksAI/README.md) | `Inference/FireworksAI` | احسبه ضمن الميزانية كخدمة مدفوعة حسب الاستخدام، ما لم تتحقّق من رصيد الحساب الحالي. | [المصدر الرسمي](https://fireworks.ai/pricing) |
| [Cloudflare Workers AI](Inference/CloudflareWorkersAI/README.md) | `Inference/CloudflareWorkersAI` | حصة مشمولة وخطط مدفوعة؛ بعض النماذج تتطلّب خطة Paid. | [المصدر الرسمي](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## النماذج القابلة للتنزيل والانفتاح

| المدخل | المجلد | الوصول أو الترخيص | المصدر |
| --- | --- | --- | --- |
| [OLMo](OpenSource/Models/OLMo/README.md) | `OpenSource/Models/OLMo` | عائلة Ai2 OLMo 2. ينشر المزوّد الأوزان وشيفرة التدريب والبيانات ومواد إعادة إنتاج النتائج. تحقّق من نقطة الحفظ المحدّدة وجميع التراخيص الأصلية؛ ولا يُعد ذلك شهادة امتثال مستقلة. | [المصدر الرسمي](https://allenai.org/blog/olmo2) |
| [OpenAI gpt-oss](OpenWeights/Models/GptOss/README.md) | `OpenWeights/Models/GptOss` | gpt-oss-20b / 120b. تنطبق Apache 2.0 على الإصدارات المذكورة ذات الأوزان المفتوحة. ليست خدمة ChatGPT المستضافة ولا تعني أن بيانات التدريب متاحة. | [المصدر الرسمي](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) |
| [Qwen](OpenWeights/Models/Qwen/README.md) | `OpenWeights/Models/Qwen` | Qwen3-8B. تنطبق Apache 2.0 على نقطة الحفظ هذه. تحقّق من الأحجام والإصدارات الأخرى كلًّا على حدة. | [المصدر الرسمي](https://huggingface.co/Qwen/Qwen3-8B) |
| [DeepSeek-R1](OpenWeights/Models/DeepSeekR1/README.md) | `OpenWeights/Models/DeepSeekR1` | إصدار DeepSeek-R1. تنطبق MIT على الأوزان الرئيسية والمستودع وفق الوثائق. قد تترتّب على النسخ المقطّرة التزامات ترخيص أصلية؛ تحقّق من بطاقة النموذج المعني. | [المصدر الرسمي](https://github.com/deepseek-ai/DeepSeek-R1#6-license) |
| [Mistral Small](OpenWeights/Models/MistralSmall/README.md) | `OpenWeights/Models/MistralSmall` | Small 3.1 24B Instruct 2503. تنطبق Apache 2.0 على هذا الإصدار، لا على جميع نماذج Mistral. | [المصدر الرسمي](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) |
| [IBM Granite](OpenWeights/Models/IBMGranite/README.md) | `OpenWeights/Models/IBMGranite` | Granite 3.3 8B Instruct. تنطبق Apache 2.0 على نقطة الحفظ المذكورة؛ لا تعمّمها على إصدارات أخرى غير ذات صلة. | [المصدر الرسمي](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) |
| [Meta Llama](OpenWeights/Models/Llama/README.md) | `OpenWeights/Models/Llama` | Llama 3.3. تخضع لرخصة Llama Community License الخاصة، لا لترخيص Apache أو MIT، ولا لتصنيف عام كمصدر مفتوح. | [المصدر الرسمي](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) |
| [Google Gemma](OpenWeights/Models/Gemma/README.md) | `OpenWeights/Models/Gemma` | إصدارات Gemma تخضع لشروط Gemma Terms الخاصة؛ ليست تطبيق Gemini، ولا يعني ذلك تصنيفها عمومًا كمصدر مفتوح. | [المصدر الرسمي](https://gemma.ai/resources/terms/) |

## بيئات التشغيل والمكتبات مفتوحة المصدر

| المدخل | المجلد | الوصول أو الترخيص | المصدر |
| --- | --- | --- | --- |
| [Ollama](OpenSource/Tools/Ollama/README.md) | `OpenSource/Tools/Ollama` | شيفرة بيئة التشغيل مرخّصة بموجب MIT. يحتفظ كل نموذج منزّل بترخيصه الخاص. | [المصدر الرسمي](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [llama.cpp](OpenSource/Tools/LlamaCpp/README.md) | `OpenSource/Tools/LlamaCpp` | محرك استدلال بترخيص MIT. حقوق الأوزان مستقلة عن بيئة التشغيل. | [المصدر الرسمي](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| [vLLM](OpenSource/Tools/VLLM/README.md) | `OpenSource/Tools/VLLM` | محرك تقديم خدمة بترخيص Apache 2.0؛ موارد حوسبة الخادم وشروط النموذج منفصلة. | [المصدر الرسمي](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [Hugging Face Transformers](OpenSource/Tools/Transformers/README.md) | `OpenSource/Tools/Transformers` | مكتبة بترخيص Apache 2.0؛ تراخيص النموذج ومجموعة البيانات منفصلة. | [المصدر الرسمي](https://github.com/huggingface/transformers/blob/main/LICENSE) |
