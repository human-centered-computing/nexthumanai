[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# Yapay zekâ sağlayıcıları ve modelleri envanteri

[NextHumanAI ana sayfası](../README.tr.md)

**Kontrol tarihi:** 2026-12-11. Başlangıç niteliğinde, genişletilebilir bir katalogdur; tüm hizmet ve model sürümlerini kapsamaz. Mevcut kategorileri gösterir; kurulum, bağlantı, ödeme onayı, erişim yetkisi veya sağlayıcı talimatı vermez. İngilizce dizin adları değişmez.

- Ücretsiz hizmet erişimi: sınırlar, uygun bölgeler ve veri koşulları değişebilir. Sohbet aboneliğine API kredisi otomatik olarak dahil değildir.
- Ücretli barındırılan erişim: kullanmadan önce resmî planı ve harcama sınırlarını kontrol edin. Deneme, ücretsiz kredi, dış erişim veya yetki varsaymayın.
- Açık ağırlıklar: indirilebilir bir kontrol noktası izin verici veya özel lisansla sunulabilir. Ağırlıkların erişilebilir olması eğitim verilerinin, eğitim kodunun veya sistemin tamamen açık olduğunu göstermez. Modelin tam sürümüne ve koşullarına uyun. [Açık Kaynak Yapay Zekâ Tanımı](https://opensource.org/ai/open-source-ai-definition)
- Açık kaynak çalışma ortamı: çalışma ortamı ile modelin lisansları ayrıdır. Yerel yazılım da donanım ve kaynak gerektirebilir; açık kaynak, barındırılan bir fiyat planı değildir.

Yapılandırma: tüm girdiler ortak başlangıç talimatına atıfta bulunur. Bağlı sağlayıcı, kalıcı profil veya yazılım kurulumu anlamına gelmez. Mevcut 55 NextLife modül kartı şu listede yer alır [Modüller](../MODULES.tr.md).

## İşe başlamadan önce etik

Her görevde zorunlu etik kontrolü: NextEthics’i, yapay zekâ desteği kurallarını ve ilgili modül/rol etik sayfasını okuyun. Gerçekten okuduğunuz sürümleri ve kuralları kaydedin. Eksik, okunamayan veya çelişkili kurallar izin vermez; eksikliği bildirin ve çözülene kadar etkilenen çalışmayı durdurun. Modül seçimi ve erişim engelleri için ortak kılavuzu kullanın.

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · [Yapay zekâ destek kuralları](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md) · [Ortak başlangıç kılavuzu](START.tr.md)

## NextHumanAI görevi başlatın

Bu tek ana komutu yeni sohbette bir kez kullan. Sonra görevini kendi sözlerinle anlat. Model kendi sağlayıcısını ve uygun modülü bulur; ayrı kart veya alt komut kopyalaman gerekmez. [START](START.tr.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.tr.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Turkish (Türkçe) unless I explicitly ask to switch languages.
```

[NextAgora](https://github.com/human-centered-computing/nextagora/blob/main/NextHumanAI/NextAgora/README.md)

## Barındırılan asistanlar

| Girdi | Dizin | Erişim veya lisans | Kaynak |
| --- | --- | --- | --- |
| [ChatGPT](ChatGPT/README.md) | `ChatGPT` | Kullanım sınırları olan ücretsiz erişim ve ücretli planlar. Uygulama erişimi API kullanımını içermez. | [Resmî kaynak](https://chatgpt.com/pricing/) |
| [Gemini](Gemini/README.md) | `Gemini` | Sınırlı ücretsiz erişim ve ücretli Google AI planları; erişilebilirlik hesaba ve bölgeye bağlıdır. | [Resmî kaynak](https://gemini.google/subscriptions/) |
| [Claude](Claude/README.md) | `Claude` | Sınırlı ücretsiz erişim; ücretli bireysel ve ekip planları. | [Resmî kaynak](https://claude.com/pricing) |
| [Microsoft Copilot](MicrosoftCopilot/README.md) | `MicrosoftCopilot` | Ücretsiz tüketici hizmeti; ücretli Microsoft 365 seçenekleri ayrıdır. | [Resmî kaynak](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| [GitHub Copilot](GitHubCopilot/README.md) | `GitHubCopilot` | Sınırlı ücretsiz plan ve kullanım sınırları olan ücretli planlar. | [Resmî kaynak](https://github.com/features/copilot/plans) |
| [Perplexity](Perplexity/README.md) | `Perplexity` | Ücretsiz Standard deneyimi ve ücretli planlar. Gelişmiş sorguların sınırsız olduğunu varsaymayın. | [Resmî kaynak](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) |
| [Grok](Grok/README.md) | `Grok` | Sağlayıcının listelediği sınırlı erişim ve ücretli planlar; kullanılan hizmeti ve ülkeyi kontrol edin. | [Resmî kaynak](https://x.ai/pricing) |
| [DeepSeek Chat](DeepSeekChat/README.md) | `DeepSeekChat` | Ücretsiz sohbet erişimi; kullanıma göre ücretlenen API ayrı bir üründür. | [Resmî kaynak](https://www.deepseek.com/news/deepseek-app/) |
| [Mistral Vibe (formerly Le Chat)](MistralVibe/README.md) | `MistralVibe` | Ücretsiz erişim ve ücretli plan seçenekleri; uygulamanın güncel adı Vibe. | [Resmî kaynak](https://mistral.ai/pricing/) |

## Barındırılan çıkarım API’leri

| Girdi | Dizin | Erişim veya lisans | Kaynak |
| --- | --- | --- | --- |
| [OpenAI API](Inference/OpenAI/README.md) | `Inference/OpenAI` | Kullanım bazlı API ücretlendirmesi; ücretsiz kredi veya ChatGPT aboneliği kapsamı varsayılmaz. | [Resmî kaynak](https://openai.com/api/pricing/) |
| [Gemini API](Inference/Gemini/README.md) | `Inference/Gemini` | Uygun modellerde ücretsiz katman ve ücretli kullanım. Hesap, veri kullanım koşulları ve güncel sınırlar kontrol edilmelidir. | [Resmî kaynak](https://ai.google.dev/gemini-api/docs/pricing) |
| [Anthropic API](Inference/Anthropic/README.md) | `Inference/Anthropic` | Modele ve özelliklere göre kullanım bazlı ücret; Claude uygulamasının planları ayrıdır. | [Resmî kaynak](https://platform.claude.com/docs/en/about-claude/pricing) |
| [DeepSeek API](Inference/DeepSeek/README.md) | `Inference/DeepSeek` | Kullanım bazlı ücret; ücretsiz sohbet erişimi API kredisi değildir. | [Resmî kaynak](https://api-docs.deepseek.com/quick_start/pricing/) |
| [Mistral API](Inference/Mistral/README.md) | `Inference/Mistral` | Sağlayıcı API ücretlerini listeler; çalıştırmadan önce hesap katmanını veya kredilerini doğrulayın. | [Resmî kaynak](https://mistral.ai/pricing/) |
| [OpenRouter](Inference/OpenRouter/README.md) | `Inference/OpenRouter` | Sınırlı ücretsiz model rotaları ve ayrı ücretli rotalar vardır. Altta yatan sağlayıcıyı ve saklama kurallarını doğrulayın. | [Resmî kaynak](https://openrouter.ai/pricing) |
| [Hugging Face Inference Providers](Inference/HuggingFaceInference/README.md) | `Inference/HuggingFaceInference` | Dahil krediler plana bağlıdır; yönlendirilen çıkarımın aşımı ücretlendirilebilir. | [Resmî kaynak](https://huggingface.co/docs/inference-providers/pricing) |
| [GroqCloud](Inference/GroqCloud/README.md) | `Inference/GroqCloud` | Hız sınırı olan ücretsiz katman ve ücretli Developer erişimi; güncel sınırları doğrulayın. | [Resmî kaynak](https://console.groq.com/docs/billing-faqs) |
| [Together AI](Inference/TogetherAI/README.md) | `Inference/TogetherAI` | Güncel hesap kredileri doğrulanmadıkça ücretli/kullanım bazlı olarak bütçeleyin. | [Resmî kaynak](https://www.together.ai/pricing) |
| [Fireworks AI](Inference/FireworksAI/README.md) | `Inference/FireworksAI` | Güncel hesap kredileri doğrulanmadıkça ücretli/kullanım bazlı olarak bütçeleyin. | [Resmî kaynak](https://fireworks.ai/pricing) |
| [Cloudflare Workers AI](Inference/CloudflareWorkersAI/README.md) | `Inference/CloudflareWorkersAI` | Dahil kota ve ücretli planlar; bazı modeller Paid planını gerektirir. | [Resmî kaynak](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## İndirilebilir modeller ve açıklık

| Girdi | Dizin | Erişim veya lisans | Kaynak |
| --- | --- | --- | --- |
| [OLMo](OpenSource/Models/OLMo/README.md) | `OpenSource/Models/OLMo` | Ai2 OLMo 2 ailesi. Sağlayıcı ağırlıkları, eğitim kodunu, verileri ve yeniden üretilebilirlik materyallerini yayımlar. Tam model kontrol noktasını ve üst kaynakların tüm lisanslarını doğrulayın; bağımsız uygunluk belgesi anlamına gelmez. | [Resmî kaynak](https://allenai.org/blog/olmo2) |
| [OpenAI gpt-oss](OpenWeights/Models/GptOss/README.md) | `OpenWeights/Models/GptOss` | gpt-oss-20b / 120b. Bu açık ağırlıklı sürümler Apache 2.0 kapsamındadır; barındırılan ChatGPT hizmetiyle aynı ürün değildir ve eğitim verilerinin açık olduğu anlamına gelmez. | [Resmî kaynak](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) |
| [Qwen](OpenWeights/Models/Qwen/README.md) | `OpenWeights/Models/Qwen` | Qwen3-8B. Bu model kontrol noktası Apache 2.0 kapsamındadır. Diğer boyutları ve sürümleri ayrı ayrı kontrol edin. | [Resmî kaynak](https://huggingface.co/Qwen/Qwen3-8B) |
| [DeepSeek-R1](OpenWeights/Models/DeepSeekR1/README.md) | `OpenWeights/Models/DeepSeekR1` | DeepSeek-R1 sürümü. Ana ağırlıklar/depo için belgelenen lisans MIT’dir. Damıtılmış modeller üst kaynak lisanslarından doğan yükümlülükler içerebilir; ilgili model kartını doğrulayın. | [Resmî kaynak](https://github.com/deepseek-ai/DeepSeek-R1#6-license) |
| [Mistral Small](OpenWeights/Models/MistralSmall/README.md) | `OpenWeights/Models/MistralSmall` | Small 3.1 24B Instruct 2503. Apache 2.0 bu sürüm için geçerlidir, bütün Mistral modelleri için değil. | [Resmî kaynak](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) |
| [IBM Granite](OpenWeights/Models/IBMGranite/README.md) | `OpenWeights/Models/IBMGranite` | Granite 3.3 8B Instruct. Apache 2.0 bu model kontrol noktası için geçerlidir; ilgisiz sürümlere genellemeyin. | [Resmî kaynak](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) |
| [Meta Llama](OpenWeights/Models/Llama/README.md) | `OpenWeights/Models/Llama` | Llama 3.3. Özel Llama Community License geçerlidir; Apache/MIT değildir ve genel bir açık kaynak sınıflandırması değildir. | [Resmî kaynak](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) |
| [Google Gemma](OpenWeights/Models/Gemma/README.md) | `OpenWeights/Models/Gemma` | Gemma sürümleri özel Gemma Terms koşullarına tabidir. Gemini uygulaması değildir ve genel bir açık kaynak sınıflandırması değildir. | [Resmî kaynak](https://gemma.ai/resources/terms/) |

## Açık kaynak çalışma ortamları ve kitaplıklar

| Girdi | Dizin | Erişim veya lisans | Kaynak |
| --- | --- | --- | --- |
| [Ollama](OpenSource/Tools/Ollama/README.md) | `OpenSource/Tools/Ollama` | Çalıştırma kodu MIT lisanslıdır. İndirilen her model kendi lisansını korur. | [Resmî kaynak](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [llama.cpp](OpenSource/Tools/LlamaCpp/README.md) | `OpenSource/Tools/LlamaCpp` | MIT lisanslı çıkarım motoru. Ağırlıkların kullanım hakları çalıştırma ortamından bağımsızdır. | [Resmî kaynak](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| [vLLM](OpenSource/Tools/VLLM/README.md) | `OpenSource/Tools/VLLM` | Apache 2.0 lisanslı sunum motoru; sunucu işlem kaynakları ve model koşulları ayrıdır. | [Resmî kaynak](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [Hugging Face Transformers](OpenSource/Tools/Transformers/README.md) | `OpenSource/Tools/Transformers` | Apache 2.0 lisanslı kitaplık; model ve veri kümesi lisansları ayrıdır. | [Resmî kaynak](https://github.com/huggingface/transformers/blob/main/LICENSE) |
