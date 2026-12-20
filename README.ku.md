[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![Navê Next Human AI bi stêrkan li ser du kesên ku fîlên dabînkerên cuda dihûnin](assets/module-cover-constellations.webp)

NextHumanAI rêwerzên karê hevkariya mirov û AI di NextLife de dide; ew bi dabînerekî ve girêdayî nîne. Ev depo ne motora AI ye, ne jî girêdanek e. NextHuman pîvanan diyar dike, NextAI dema pêwîst be binesaziya teknîkî dide, NextRoadmap ji bo analîz û plansaziyê ye. Biryar, erêkirin û weşandin li ser mirov in.

**Hûnandin.** 32 stêrk alîkarên serhêl, API, modelên ku dikarin bên daxistin û amûrên herêmî nîşan didin. Ronahiya stêrkan dibe fîl; mirov fîlan û neqşê hilbijêrin. Ev wêne beşdariyên muhtemel nîşan dide, ne girêdan an destûrên çalak.

## Ji vir dest pê bike

[Ferman](Commands/README.ku.md) · [Kataloga modulan](MODULES.ku.md) · [Rêwerzên hevpar](AGENTS.md) · [Testa dabînkeran](TESTING.md)

Vê fermana yekane carekê di danişîneke nû de bi kar bîne. Paşê erkê bi gotinên xwe rave bike. Model dabînkerê xwe û modulê peyda dike; pêdivî bi karta cuda an fermana binî tune ye. [START](Providers/START.ku.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ku.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Kurmanji (Kurmancî) unless I explicitly ask to switch languages.
```

### Hilbijartina modulê piştî destpêkê

Ger modul an erk nehatibe diyarkirin, pêşî navên modulên ku ji kataloga Commands a bi zimanê hilbijartî piştrast kirine di bersivê de rêz bike. Paşê bipirse: **Tu dixwazî bi kîjan modulê dest pê bikî?** Girêdan bi tenê ne lîste ye. Heke lîste ne temam be, vê yekê bibêje; heke tu navî piştrast nebû, pirsgirêka gihîştinê ragihîne.

Model rewşa rêza kar, katalog, xwendin û nivîsandinê nîşan dide. Heke erk tune be, berê dipirse ka kîjan modula NextLife tê xwestin. Piştî hilbijartinê rûpelên etîk, erk û fermanên modulê vedike û vebijarkên piştrastkirî nîşan dide. Kopîkirina fermanê ne pêwîst e.

Mînak: Di NextAgora de gera vekirî ya dawî ya NH-001 tenê wek pêşnûme bidomîne. Tenê agahiyên destûrdar bide. Girêdana GitHub bi tena xwe kar nade meşandin û destûrê nade.

## NextHumanAI çawa dixebite?

![Diyagrama rêza karê NextHumanAI](assets/workflow.ku.svg)

1. Mirov erkê diyar dike; model dabînker, modul, erk û guhertoya çavkaniyê dibîne.
2. Berî karê NextEthics û rêgezên têkildar bixwîne; gihîştin û destûran kontrol bike. Heke rêgezek kêm an nakok be, karê têkildar rawestîne.
3. Delîl, encam û pêşniyaran ji hev cuda bike. Heke biryara mirov pêwîst be, vebijarkan nîşan bide û bisekine. NextApproval biryarê tomar dike, lê nade.
4. Çavkanî, guherto, nezelalî û gava din nîşan bide.

## Qada kar

Ji bo 55 modulên NextLife kartên karê hene. Rê û fermanên kopîkirinê îngilîzî ne. Karta modulê ne delîla girêdana çalak e ne jî destûr e. Agahiyên taybet li gorî destûrên depoyê têne xwendin.

## Dabînker

Her girêdan karta destpêkê ya dabînker vekirî dike. Agahiyên gihîştinê û lîsansê di lîsteyê de ne. Kart ne hesabê girê dide ne jî destûrê dide. [Lîsteya tevahî](Providers/README.ku.md) · [Rêbera destpêka hevpar](Providers/START.ku.md)

### Alîkarên serhêl

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### API-yên serhêl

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

### Modelên ku tên daxistin

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### Amûr û pirtûkxaneyên çavkaniya vekirî

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## Berê etîk

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.ku.md) · [Rêgezên alîkariya AI](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md)

Berî her erkê NextEthics û rêgezên etîk ên AI, modul û rolê bixwîne. Tenê guhertoyên ku te bi rastî xwendine tomar bike. Rêgezên kêm, negihîştî an nakok ragihîne û karê têkildar rawestîne.
