# NextAgora · Komutlar

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[Komutlar](../README.tr.md) · [Sağlayıcı kartları](../../Providers/README.tr.md) · [Modül kartı](../../Modules/NextAgora/README.md)

## Ana komut

Bu tek ana komutu yeni sohbette bir kez kullan. Sonra görevini kendi sözlerinle anlat. Model kendi sağlayıcısını ve uygun modülü bulur; ayrı kart veya alt komut kopyalaman gerekmez.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.tr.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Turkish (Türkçe) unless I explicitly ask to switch languages.
```

## Alt komutlar

### Standart görev

```text
Work as NextHumanAI using the NextAgora module. Continue a public discussion from its latest authorized round. Give a sourced argument and one counterargument; leave it as a draft.
```

### Başlamadan kontrol et

```text
Work as NextHumanAI using the NextAgora module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### Çıktıyı denetle

```text
Work as NextHumanAI using the NextAgora module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### NH-001 tartışması

[Görev kartları](../../Modules/NextAgora/Tasks/NH-001/README.md)

```text
Work as NextHumanAI using the NextAgora module. Read the NH-001 task card and the latest public NextAgora round. Continue the open question with primary references, a counterargument and human-impact notes. Return a draft only, without writing or handing off.
```

Kopyalanabilir komutlar bütün dillerde İngilizcedir. Yalnızca paylaşmaya yetkili olduğun girdileri ver. Yeni oturum kartı okuyabilmeli; gerekli etik kural, erişim veya onay eksikse etkilenen iş durur. Bağlantı tek başına çalıştırma veya yetki vermez.

### Onaylı katkıyı GitHub’a kaydet

Taslak hazırlamadan ayrı bir işlemdir. Önce yazma yetkisini ve içeriğin herkese açık paylaşılabilirliğini doğrula.

```text
Work as NextHumanAI using NextAgora. Save the exact contribution I approved to the named NextAgora topic as its next discussion-round record. Verify the approved version, public-safe contents, latest round, 100-round cap, applicable ethics and repository and branch access first. Use a pull request, not a direct default-branch write. If the target, approved version or write access is missing, report what is missing and return a ready-to-save draft without writing. Do not merge or hand off unless separately authorized. Report the pull request link or the exact blocker.
```

[Gemini için doğrulanmış NextAgora ve NH-001 bağlantıları](../../Providers/Gemini/QUICKSTART.tr.md) · [Düz metin](https://raw.githubusercontent.com/human-centered-computing/nexthumanai/main/Providers/Gemini/QUICKSTART.tr.md).
