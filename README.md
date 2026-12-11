# NextHumanAI

A provider-neutral instruction repository for human--AI collaboration in NextLife. **This repository contains English Markdown instructions, not an AI runtime or connector.** NextRoadmap remains the analysis and planning workspace. NextHuman defines collaboration criteria; NextHumanAI applies them as an assistance role. NextAI is optional technical infrastructure. People retain responsibility for decisions, approvals and releases.

## Start here

[Providers](#providers) · [Modules](MODULES.md) · [Ethics first](#ethics-first)

1. Read [common instructions](AGENTS.md).
2. Pick a module from the [module catalog](MODULES.md). Open its README, then `ChatGPT/`, `Gemini/` or `OpenSource/`, then the relevant `Tasks/` card.
3. Give a normal request, for example: “Help me with NH-001 in NextAgora as Dark Center, draft only.” If the model has not loaded this repository in that session, supply the link or approved excerpts first.
4. See [the cross-provider test](TESTING.md). No external provider has been authorized or tested by the existence of this repository.

## Scope
55 active NextLife repositories visible on 11 December 2026 and a role card for each. Paths, commands and canonical content are English. A module profile is a working instruction, not evidence of a live service or a permission. Private source references remain subject to each repository’s permissions.

## Providers

Open a provider folder to see its NextHumanAI start card. Use the [full inventory](Providers/README.md) for access and license notes and the [shared start guide](Providers/START.md) for the required steps. These cards do not grant permissions or connect an account.

### Hosted assistants

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe (formerly Le Chat)](Providers/MistralVibe/)

### Hosted inference APIs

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

### Downloadable models and openness

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### Open-source runtimes and libraries

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## Ethics first

**Required ethics check (before every task):** Read [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md), its [AI assistance rules](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md), and the relevant module/role ethics page. Record the rules and versions actually read. Missing, unreadable or conflicting rules do not grant permission; report the gap and stop any affected work until it is resolved. Use [the common start guide](Providers/START.md) to select the module and handle unavailable access.
