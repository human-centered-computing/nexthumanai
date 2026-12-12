[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextSetup · Komutlar

[Komutlar](../README.tr.md) · [Modül kartı](../../Modules/NextSetup/README.md) · [NextHumanAI](../../Providers/START.tr.md)

Ortak başlangıç rehberini kullan; örnek komutlar yetki vermez.

Önce hedefi seç: **Kendi bilgisayarımda kur** veya **Uzak sunucuda kur**. Uzak kurulum sürümü doğrulanmadıysa yalnızca ön koşulları incele; yerel komutu sunucuda kurulum komutu olarak verme.

## Kendi kendine kurulum

Kullanıcının uygulayacağı adımları göster, komutları çalıştırma.

```text
Work as NextHumanAI using the NextSetup module. Guide me through self-service installation for my selected profile and computer. Do not run commands.
```

## Yapay zekâ destekli otomatik kurulum

Rutin yerel adımları yalnızca doğrulanmış bir sürüm, desteklenen yerel araç ve belirli plana verilmiş onay varsa yürüt. Paket veya yetki eksikse dur.

```text
Work as NextHumanAI using the NextSetup module. Ask whether to install on my computer or a remote server, then verify the official release, prerequisites, profile and exact target. Explain the exact changes and ask for my approval of the exact installation plan. Then run only release-supported, approved routine steps with an authorized tool and report what you actually verified.
```
