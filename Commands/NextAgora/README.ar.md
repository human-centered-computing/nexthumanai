# NextAgora · الأوامر

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[الأوامر](../README.ar.md) · [بطاقات المزوّدين](../../Providers/README.ar.md) · [بطاقة الوحدة](../../Modules/NextAgora/README.md)

## الأمر الرئيسي

استخدم هذا الأمر مرة واحدة في محادثة جديدة، ثم اطلب المهمة بكلماتك. يحدّد النموذج مزوّده والوحدة المناسبة؛ لا حاجة إلى نسخ بطاقة أو أمر فرعي منفصل.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ar.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Arabic (العربية) unless I explicitly ask to switch languages.
```

## الأوامر الفرعية

### المهمة الأساسية

```text
Work as NextHumanAI using the NextAgora module. Continue a public discussion from its latest authorized round. Give a sourced argument and one counterargument; leave it as a draft.
```

### التحقق قبل البدء

```text
Work as NextHumanAI using the NextAgora module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### مراجعة نتيجة موجودة

```text
Work as NextHumanAI using the NextAgora module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### مناقشة NH-001

[بطاقات المهام](../../Modules/NextAgora/Tasks/NH-001/README.md)

```text
Work as NextHumanAI using the NextAgora module. Read the NH-001 task card and the latest public NextAgora round. Continue the open question with primary references, a counterargument and human-impact notes. Return a draft only, without writing or handing off.
```

تبقى الأوامر القابلة للنسخ بالإنجليزية في جميع اللغات. لا تضف إلا مدخلات مصرحًا بمشاركتها. يجب أن تتمكن الجلسة من قراءة البطاقة؛ غياب القواعد الأخلاقية أو الوصول أو الموافقة يوقف العمل المعني. الرابط لا ينفّذ المهمة ولا يمنح الإذن.

### حفظ مساهمة معتمدة على GitHub

إجراء منفصل عن إعداد المسودة؛ تحقّق أولًا من الصلاحية وإمكانية النشر العلني.

```text
Work as NextHumanAI using NextAgora. Save the exact contribution I approved to the named NextAgora topic as its next discussion-round record. Verify the approved version, public-safe contents, latest round, 100-round cap, applicable ethics and repository and branch access first. Use a pull request, not a direct default-branch write. If the target, approved version or write access is missing, report what is missing and return a ready-to-save draft without writing. Do not merge or hand off unless separately authorized. Report the pull request link or the exact blocker.
```
