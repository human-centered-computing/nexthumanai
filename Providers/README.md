[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# AI provider and model inventory

[NextHumanAI home](../README.md)

**Checked:** 2026-12-11. Initial, expandable catalog—not an exhaustive list of every service or model release. It records available categories, not an installation, connection, billing approval, access grant or provider instruction. English path names are stable.

- **Free service access:** limits, eligible regions and data terms can change. A chat subscription does not automatically include API credits.
- **Paid hosted access:** consult the official plan and any spending guard before use. Do not assume a trial, free credit, external access or authority from this inventory.
- **Open weights:** a downloadable checkpoint may use a permissive or a custom license. Weight availability alone does not establish open training data, training code, or a fully open system. Follow the exact model version and terms; see the [Open Source AI Definition](https://opensource.org/ai/open-source-ai-definition).
- **Open-source runtime:** the runtime license and model license are separate; using local software may still require hardware and resources. Open source is not a hosted price plan.

**Configuration:** All inventoried entries refer to a shared start instruction. No provider connection, persisted profile or software installation is implied. The existing 55 NextLife module cards remain under [Modules](../MODULES.md).

## Ethics before work

**Required ethics check (before every task):** Read [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md), its [AI assistance rules](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md), and the relevant module/role ethics page. Record the rules and versions actually read. Missing, unreadable or conflicting rules do not grant permission; report the gap and stop any affected work until it is resolved. Use [the common start guide](START.md) to select the module and handle unavailable access.

## Start a NextHumanAI task

Use this same command once in a new AI conversation. Then ask for tasks in your own words. The model finds its provider and the appropriate module; you do not need to copy a separate card or subcommand. [START](START.md#copyable-first-instruction)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in English unless I explicitly ask to switch languages.
```

[NextAgora](https://github.com/human-centered-computing/nextagora/blob/main/NextHumanAI/NextAgora/README.md)

## Hosted assistants

| Entry | Folder | Access or license | Source |
| --- | --- | --- | --- |
| [ChatGPT](ChatGPT/README.md) | `ChatGPT` | Free with usage limits; paid plans. App access does not include API usage. | [Official source](https://chatgpt.com/pricing/) |
| [Gemini](Gemini/README.md) | `Gemini` | Limited free access and paid Google AI plans; availability depends on account and region. | [Official source](https://gemini.google/subscriptions/) |
| [Claude](Claude/README.md) | `Claude` | Free access with limits; paid individual/team plans. | [Official source](https://claude.com/pricing) |
| [Microsoft Copilot](MicrosoftCopilot/README.md) | `MicrosoftCopilot` | Free consumer service; paid Microsoft 365 options are distinct. | [Official source](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| [GitHub Copilot](GitHubCopilot/README.md) | `GitHubCopilot` | Limited free plan and paid plans with usage limits. | [Official source](https://github.com/features/copilot/plans) |
| [Perplexity](Perplexity/README.md) | `Perplexity` | Free Standard experience and paid plans. Do not assume unlimited advanced queries. | [Official source](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) |
| [Grok](Grok/README.md) | `Grok` | Limited access and paid plans listed by the provider; check surface and country. | [Official source](https://x.ai/pricing) |
| [DeepSeek Chat](DeepSeekChat/README.md) | `DeepSeekChat` | Free chat entry; API metering is a separate product. | [Official source](https://www.deepseek.com/news/deepseek-app/) |
| [Mistral Vibe (formerly Le Chat)](MistralVibe/README.md) | `MistralVibe` | Free entry and paid plan options; current app name is Vibe. | [Official source](https://mistral.ai/pricing/) |

## Hosted inference APIs

| Entry | Folder | Access or license | Source |
| --- | --- | --- | --- |
| [OpenAI API](Inference/OpenAI/README.md) | `Inference/OpenAI` | Metered API pricing; no assumption of free credits or ChatGPT subscription coverage. | [Official source](https://openai.com/api/pricing/) |
| [Gemini API](Inference/Gemini/README.md) | `Inference/Gemini` | Free tier on eligible models and paid usage. Account, data-use terms and current limits must be checked. | [Official source](https://ai.google.dev/gemini-api/docs/pricing) |
| [Anthropic API](Inference/Anthropic/README.md) | `Inference/Anthropic` | Metered pricing by model and features; Claude app plans are separate. | [Official source](https://platform.claude.com/docs/en/about-claude/pricing) |
| [DeepSeek API](Inference/DeepSeek/README.md) | `Inference/DeepSeek` | Metered usage; free chat access is not API credit. | [Official source](https://api-docs.deepseek.com/quick_start/pricing/) |
| [Mistral API](Inference/Mistral/README.md) | `Inference/Mistral` | Provider lists API rates; verify the applicable account tier or credits before running. | [Official source](https://mistral.ai/pricing/) |
| [OpenRouter](Inference/OpenRouter/README.md) | `Inference/OpenRouter` | Limited free model routes exist; paid routes are distinct. Verify underlying provider and retention rules. | [Official source](https://openrouter.ai/pricing) |
| [Hugging Face Inference Providers](Inference/HuggingFaceInference/README.md) | `Inference/HuggingFaceInference` | Included credits depend on plan; excess routed inference can be billed. | [Official source](https://huggingface.co/docs/inference-providers/pricing) |
| [GroqCloud](Inference/GroqCloud/README.md) | `Inference/GroqCloud` | Free rate-limited tier and paid Developer access; confirm current limits. | [Official source](https://console.groq.com/docs/billing-faqs) |
| [Together AI](Inference/TogetherAI/README.md) | `Inference/TogetherAI` | Budget as paid/usage-based unless current account credits are verified. | [Official source](https://www.together.ai/pricing) |
| [Fireworks AI](Inference/FireworksAI/README.md) | `Inference/FireworksAI` | Budget as paid/usage-based unless current account credits are verified. | [Official source](https://fireworks.ai/pricing) |
| [Cloudflare Workers AI](Inference/CloudflareWorkersAI/README.md) | `Inference/CloudflareWorkersAI` | Included allowance and paid plans; some models require Paid. | [Official source](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## Downloadable models and openness

| Entry | Folder | Access or license | Source |
| --- | --- | --- | --- |
| [OLMo](OpenSource/Models/OLMo/README.md) | `OpenSource/Models/OLMo` | Ai2 OLMo 2 family. Provider publishes weights, training code, data and reproducibility materials. Check the exact checkpoint and all upstream licenses; no independent compliance certification is implied. | [Official source](https://allenai.org/blog/olmo2) |
| [OpenAI gpt-oss](OpenWeights/Models/GptOss/README.md) | `OpenWeights/Models/GptOss` | gpt-oss-20b / 120b. Apache 2.0 on the named open-weight releases; not the same product as the hosted ChatGPT service or a claim about training-data availability. | [Official source](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) |
| [Qwen](OpenWeights/Models/Qwen/README.md) | `OpenWeights/Models/Qwen` | Qwen3-8B. Apache 2.0 for this checkpoint. Check other sizes and releases independently. | [Official source](https://huggingface.co/Qwen/Qwen3-8B) |
| [DeepSeek-R1](OpenWeights/Models/DeepSeekR1/README.md) | `OpenWeights/Models/DeepSeekR1` | DeepSeek-R1 release. MIT as documented for the main weights/repository. Distilled variants may carry upstream license obligations; verify the exact card. | [Official source](https://github.com/deepseek-ai/DeepSeek-R1#6-license) |
| [Mistral Small](OpenWeights/Models/MistralSmall/README.md) | `OpenWeights/Models/MistralSmall` | Small 3.1 24B Instruct 2503. Apache 2.0 for the named release, not a license for every Mistral model. | [Official source](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) |
| [IBM Granite](OpenWeights/Models/IBMGranite/README.md) | `OpenWeights/Models/IBMGranite` | Granite 3.3 8B Instruct. Apache 2.0 for the named checkpoint; do not generalize to unrelated model releases. | [Official source](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) |
| [Meta Llama](OpenWeights/Models/Llama/README.md) | `OpenWeights/Models/Llama` | Llama 3.3. Custom Llama Community License, not Apache/MIT or a blanket open-source classification. | [Official source](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) |
| [Google Gemma](OpenWeights/Models/Gemma/README.md) | `OpenWeights/Models/Gemma` | Gemma releases covered by Gemma Terms. Custom Gemma Terms; not the Gemini app and not a blanket open-source classification. | [Official source](https://gemma.ai/resources/terms/) |

## Open-source runtimes and libraries

| Entry | Folder | Access or license | Source |
| --- | --- | --- | --- |
| [Ollama](OpenSource/Tools/Ollama/README.md) | `OpenSource/Tools/Ollama` | MIT runtime code. Each downloaded model retains its own license. | [Official source](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [llama.cpp](OpenSource/Tools/LlamaCpp/README.md) | `OpenSource/Tools/LlamaCpp` | MIT inference engine. Weight rights are independent from the runtime. | [Official source](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| [vLLM](OpenSource/Tools/VLLM/README.md) | `OpenSource/Tools/VLLM` | Apache 2.0 serving engine; server compute and model terms are separate. | [Official source](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [Hugging Face Transformers](OpenSource/Tools/Transformers/README.md) | `OpenSource/Tools/Transformers` | Apache 2.0 library; model and dataset licenses are separate. | [Official source](https://github.com/huggingface/transformers/blob/main/LICENSE) |

