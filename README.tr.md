[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

**NextHumanAI**, **İnsan Merkezli Dönüşüm Mimarı Yapay Zekâsı** için kısa addır. [Adlandırma ve kanıt standardı](NEXT-HUMAN-AI-STANDARD.md).

![Yıldızlarla yazılan Next Human AI başlığının altında iki insan farklı sağlayıcılardan gelen iplikleri dokuyor](assets/module-cover-constellations.webp)

NextHumanAI, NextLife’ta insan ve yapay zekânın birlikte çalışması için sağlayıcıdan bağımsız talimatlar sunar. Bu depo bir yapay zekâ motoru veya bağlantı hizmeti değildir. NextHuman ortaklığın ölçütlerini belirler, NextAI gerektiğinde teknik altyapı sağlar, NextRoadmap analiz ve planlamayı tutar. Kararlar, onay ve yayın sorumluluğu insanlardadır.

**Dokuma.** 32 yıldız; sohbet asistanlarını, API’leri, indirilebilir modelleri ve yerel araçları temsil eder. Yıldızlardan gelen ışık ipliğe dönüşür; kullanılacak iplikleri ve deseni insanlar seçer. Bu bir iş birliği tasviridir, canlı bağlantı veya yetki göstergesi değil.

## Başlangıç

[Komutlar](Commands/README.tr.md) · [Modül listesi](MODULES.tr.md) · [Ortak talimatlar](AGENTS.md) · [Sağlayıcı testi](TESTING.md)

Bu tek ana komutu yeni sohbette bir kez kullan. Sonra görevini kendi sözlerinle anlat. Model kendi sağlayıcısını ve uygun modülü bulur; ayrı kart veya alt komut kopyalaman gerekmez. [START](Providers/START.tr.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.tr.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Turkish (Türkçe) unless I explicitly ask to switch languages.
```

### Başlangıçtan sonra modül seçimi

Modül veya görev belirtilmemişse önce seçilen dildeki Commands dizininden doğruladığın modül adlarını yanıtın içinde listele. Listeyi gösterdikten sonra sor: **Hangi modülden başlamak istiyorsun?** Yalnızca bağlantı vermek liste yerine geçmez. Dizin kısmen okunabildiyse listenin eksik olduğunu belirt ve yalnızca doğrulanan adları göster; hiçbiri doğrulanamadıysa tahmin etmek yerine erişim sorununu bildir.

Model, akışın hangi adımlarını ve komut dizinini doğrulayabildiğini, neleri okuyabildiğini ve yazma yetkisinin durumunu bildirir. Görev veya modül belirtilmemişse **“NextLife’ın hangi modülünde çalışmak istiyorsun?”** diye sorar. Seçimden sonra o modülün etik, görev ve komut sayfalarını açar ve doğruladığı seçenekleri gösterir. Birini seçebilir ya da isteğini normal dille söyleyebilirsin; alt komutu kopyalaman gerekmez.

Örnek: NextAgora’da NH-001’in son açık turunu yalnızca taslak olarak sürdür. Yalnızca paylaşmaya yetkili olduğun girdileri ekle. Bir GitHub bağlantısı tek başına işlemi çalıştırmaz veya yetki vermez.

## NextHumanAI nasıl çalışır?

![Altı aşamalı iş akışı ve durma koşulları](assets/workflow.tr.svg)

1. İnsan görevi tanımlar; model sağlayıcıyı, modül kartını, görevi ve ilgili sürümü belirler.
2. Çalışmaya başlamadan NextEthics’i ve görevle ilgili etik kuralları okur, erişim ve yetkiyi doğrular. Eksik veya çelişkili bir kural varsa etkilenen işi durdurur.
3. Kanıtı, çıkarımı ve öneriyi ayırır. İnsan kararı gerekiyorsa seçenekleri sunar ve bekler; NextApproval kararı vermez, kaydeder.
4. Kaynağı, sürümü, belirsizlikleri ve sonraki adımı bildirir.

## İnsan ve yapay zekâ çalışma protokolü

Kuralların kaynağı [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) deposudur. NextHumanAI taslak hazırlayabilir, kanıtları ve seçenekleri açıklayabilir. Yetkili insan, belirli proje, kapsam ve analiz sürümü için kararı verir. Açık onay veya o sürümle uygulamaya geçme yönündeki kayıtlı karar geçerlidir; yapay zekâ önerisi, aşama değişikliği veya başarılı test onay değildir. Karar veya sürüm doğrulanamazsa bunu belirtin ve taslağı onaylı saymayın.

Onaylı analiz akışında, yetkili NextRoadmap görünümü onay durumunu ve korunan kaynağa ait özel bağlantıyı otomatik gösterebilir; analiz metnini kopyalamaz. Bağlantı, güncel proje ve kurum erişimine tabidir; GitHub’da yayınlama, birleştirme veya dağıtım yetkisi vermez. NextTeach isteğe bağlı öğrenme desteğidir; analiz onayı vermez ve insan incelemesinin yerine geçmez. Bu belge çalışan bir entegrasyonu etkinleştirmez veya doğrulamaz.

## Kapsam

55 NextLife modülü için çalışma kartı var. Yollar ve kopyalanan komutlar İngilizcedir. Modül kartı, çalışan entegrasyon veya yetki kanıtı değildir. Özel içeriğe erişim deponun izinleriyle sınırlıdır.

## Sağlayıcılar

Her bağlantı, ilgili sağlayıcının başlangıç kartını açar. Erişim ve lisans notları envanterde yer alır. Kartlar hesap bağlamaz veya yetki vermez. [Tam envanter](Providers/README.tr.md) · [Ortak başlangıç kılavuzu](Providers/START.tr.md)

### Barındırılan asistanlar

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### Barındırılan çıkarım API’leri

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

### İndirilebilir modeller

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### Açık kaynak çalıştırma araçları ve kitaplıklar

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## Önce etik

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.tr.md) · [Yapay zekâ destek kuralları](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.tr.md)

Her görevden önce NextEthics’i, AI destek kurallarını ve ilgili modül veya rol kurallarını oku. Yalnızca gerçekten okuduğun sürümleri kaydet. Bir kural eksik, erişilemez veya çelişkiliyse bunu bildir ve etkilenen işi durdur.
