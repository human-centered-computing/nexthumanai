# NextArticle · الأوامر

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[الأوامر](../README.ar.md) · [بطاقات المزوّدين](../../Providers/README.ar.md) · [بطاقة الوحدة](../../Modules/NextArticle/README.md)

## الأمر الرئيسي

استخدم هذا الأمر مرة واحدة في محادثة جديدة، ثم اطلب المهمة بكلماتك. يحدّد النموذج مزوّده والوحدة المناسبة؛ لا حاجة إلى نسخ بطاقة أو أمر فرعي منفصل.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ar.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Arabic (العربية) unless I explicitly ask to switch languages.
```

## الأوامر الفرعية

### المهمة الأساسية

```text
Work as NextHumanAI using the NextArticle module. Check the citations in this authorized draft, show unsupported claims and recommend a human review route without submitting.
```

### التحقق قبل البدء

```text
Work as NextHumanAI using the NextArticle module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### مراجعة نتيجة موجودة

```text
Work as NextHumanAI using the NextArticle module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### فحص الاستشهادات وتحديد مسار المراجعة

[بطاقات المهام](../../Modules/NextArticle/Tasks/REVIEW-ROUTING/README.md)

```text
Work as NextHumanAI using the NextArticle module. Use the exact authorized revision. Check that the citations support the claims and show three human routes: back to NextAgora, back to the author, or publication preparation. Do not choose for the human or submit.
```

### اختيار تنسيق المقال

[بطاقات المهام](../../Modules/NextArticle/Tasks/FORMAT-SELECTION/README.md)

```text
Work as NextHumanAI using the NextArticle module. For the authorized handoff, show the current article formats and ask the author to choose one or more. Without a choice, create nothing. If approved with no write access, give local commands for the selected formats only.
```

تبقى الأوامر القابلة للنسخ بالإنجليزية في جميع اللغات. لا تضف إلا مدخلات مصرحًا بمشاركتها. يجب أن تتمكن الجلسة من قراءة البطاقة؛ غياب القواعد الأخلاقية أو الوصول أو الموافقة يوقف العمل المعني. الرابط لا ينفّذ المهمة ولا يمنح الإذن.
