[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![نجوم ترسم اسم Next Human AI فوق شخصين ينسجان خيوطًا قادمة من مزوّدين مختلفين](assets/module-cover-constellations.webp)

يقدّم NextHumanAI تعليمات مستقلة عن المزوّد للتعاون بين الإنسان والذكاء الاصطناعي في NextLife. هذا المستودع ليس محرّكًا للذكاء الاصطناعي ولا موصّلًا. يحدّد NextHuman معايير التعاون، ويوفّر NextAI البنية التقنية عند الحاجة، ويُخصّص NextRoadmap للتحليل والتخطيط. تبقى القرارات والموافقات والنشر مسؤولية البشر.

**النسيج.** تمثّل النجوم الـ32 المساعدين المستضافين وواجهات البرمجة والنماذج القابلة للتنزيل والأدوات المحلية. يتحوّل ضوؤها إلى خيوط، ويختار البشر الخيوط والنمط. الصورة تمثّل مساهمات ممكنة، لا اتصالات مباشرة أو صلاحيات.

## ابدأ هنا

[الأوامر](Commands/README.ar.md) · [دليل الوحدات](MODULES.ar.md) · [التعليمات المشتركة](AGENTS.md) · [اختبار المزوّدين](TESTING.md)

استخدم هذا الأمر مرة واحدة في محادثة جديدة، ثم اطلب المهمة بكلماتك. يحدّد النموذج مزوّده والوحدة المناسبة؛ لا حاجة إلى نسخ بطاقة أو أمر فرعي منفصل. [START](Providers/START.ar.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ar.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Arabic (العربية) unless I explicitly ask to switch languages.
```

### اختيار الوحدة بعد البدء

إذا لم يحدّد المستخدم وحدة أو مهمة، فاعرض أولًا في الرد نفسه قائمة بأسماء الوحدات التي تحقّقت منها في دليل الأوامر باللغة المختارة، ثم اسأل: **بأي وحدة تودّ البدء؟** الرابط وحده لا يكفي. إذا كانت القائمة ناقصة فاذكر ذلك، وإذا تعذّر التحقّق من أي اسم فاذكر مشكلة الوصول دون تخمين.

يذكر النموذج ما تحقّق منه في المخطط والدليل، وما يمكن قراءته وحالة الكتابة. إذا لم تُذكر مهمة، يسأل أولًا عن وحدة NextLife المطلوبة. عند اختيارها يفتح صفحات الأخلاقيات والمهام والأوامر الخاصة بها ويعرض الخيارات التي تحقّق منها. لا حاجة إلى نسخ أمر فرعي.

مثال: تابع آخر جولة مفتوحة من NH-001 في NextAgora على شكل مسودّة فقط. أرفق ما تستطيع مشاركته فقط. الرابط وحده لا ينفّذ المهمة ولا يمنح إذنًا.

## كيف يعمل NextHumanAI

![مخطط سير عمل NextHumanAI](assets/workflow.ar.svg)

1. يحدّد الإنسان المهمة؛ ويطابق النموذج المزوّد والوحدة والمهمّة ونسخة المصدر.
2. اقرأ NextEthics والقواعد ذات الصلة وتحقّق من الوصول والصلاحية قبل العمل. أوقف الجزء المتأثر إذا غابت قاعدة أو تعارضت القواعد.
3. افصل الأدلة عن الاستنتاجات والمقترحات. عندما يلزم قرار بشري، اعرض الخيارات وانتظر. يسجّل NextApproval القرار ولا يتّخذه.
4. اذكر المصادر والنسخ ونقاط عدم اليقين والخطوة التالية.

## النطاق

توجد بطاقات عمل لـ55 وحدة في NextLife. المسارات والأوامر القابلة للنسخ بالإنجليزية. لا تثبت البطاقة وجود تكامل عامل أو صلاحية. يخضع الوصول إلى المحتوى الخاص لأذونات المستودع المعني.

## المزوّدون

يفتح كل رابط بطاقة بدء المزوّد. راجع الدليل لمعلومات الوصول والتراخيص. لا تربط البطاقات الحسابات ولا تمنح صلاحيات. [الدليل الكامل](Providers/README.ar.md) · [دليل البدء المشترك](Providers/START.ar.md)

### المساعدون المستضافون

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### واجهات الاستدلال المستضافة

- [OpenAI API](Providers/Inference/OpenAI/)
- [Gemini API](Providers/Inference/Gemini/)
- [Anthropic API](Providers/Inference/Anthropic/)
- [DeepSeek API](Providers/Inference/DeepSeek/)
- [Mistral API](Providers/Inference/Mistral/)
- [OpenRouter](Providers/Inference/OpenRouter/)
- [Hugging Face Inference Providers](Providers/Inference/HuggingFaceInference/)
- [GroqCloud](Providers/Inference/GroqCloud/)
- [Together AI](Providers/Inference/TogetherAI/)
- [Fireworks AI](Providers/Inference/FireworksAI/)
- [Cloudflare Workers AI](Providers/Inference/CloudflareWorkersAI/)

### النماذج القابلة للتنزيل

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### بيئات التشغيل والمكتبات مفتوحة المصدر

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## الأخلاقيات أولًا

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.ar.md) · [قواعد المساعدة بالذكاء الاصطناعي](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md)

اقرأ NextEthics وقواعد المساعدة والقواعد الخاصة بالوحدة والدور قبل كل مهمة. وثّق فقط النسخ التي قرأتها فعلًا. إذا تعذّرت قراءة قاعدة أو غابت أو تعارضت مع أخرى، أبلغ عن ذلك وأوقف العمل المتأثر.
