[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![Next Human AI written in stars above two people weaving threads from four provider constellations](assets/module-cover-constellations.webp)

A provider-neutral instruction repository for human--AI collaboration in NextLife. **This repository contains English Markdown instructions, not an AI runtime or connector.** NextRoadmap remains the analysis and planning workspace. NextHuman defines collaboration criteria; NextHumanAI applies them as an assistance role. NextAI is optional technical infrastructure. People retain responsibility for decisions, approvals and releases.

**The weave.** The 32 stars represent hosted assistants, APIs, downloadable models and local tools. Their light becomes thread as it approaches the weavers. NextHumanAI gives these different contributions a shared way to work with evidence, ethics and accountability. People decide which threads to use and what to make. The stars represent possible contributions, not live integrations, endorsements or permissions.

## Start here

[Commands](Commands/README.md) · [Workflow](#how-nexthumanai-works) · [Providers](#providers) · [Modules](MODULES.md) · [Ethics first](#ethics-first)

**For people:** Open the [user command catalog](Commands/README.md) or its [Turkish guide](Commands/README.tr.md) to pick a module. Use one provider-card startup command, then one module subcommand. The guides support eight languages; copyable commands stay in English.

1. Read [common instructions](AGENTS.md).
2. Pick a module from the [module catalog](MODULES.md). Open its README, then `ChatGPT/`, `Gemini/` or `OpenSource/`, then the relevant `Tasks/` card.
3. Give a normal request, for example: “Help me with NH-001 in NextAgora as Dark Center, draft only.” If the model has not loaded this repository in that session, supply the link or approved excerpts first.
4. See [the cross-provider test](TESTING.md). No external provider has been authorized or tested by the existence of this repository.

## How NextHumanAI works

![Workflow: human task, provider and module card, ethics and access checks, evidence-backed result, and human decision when required](assets/workflow.svg)

[English diagram](assets/workflow.svg) · [Türkçe diyagram](assets/workflow.tr.svg) · [Deutsches Ablaufdiagramm](assets/workflow.de.svg)

1. **Identify the request.** Match the actual provider, NextLife module, task card and relevant source revision.
2. **Check rules and access.** Read NextEthics and the applicable module and role rules before substantive work. Stop the affected action if a required rule, authority or access is missing. Reading and drafting do not imply permission to write.
3. **Prepare the result.** Keep evidence, inferences and proposals separate. If the task requires an authorized human decision, present the options, wait, and record the decision through NextApproval where required. A model does not grant approval, and NextApproval records the authorized human decision rather than making it.
4. **Make the result traceable.** Report the scope, sources and revisions checked, what remains uncertain, status and next decision owner.

**Example:** For a NextAgora discussion, NextHumanAI can prepare a sourced contribution. It does not post without permission or substitute for the author's decision to hand research to NextArticle. This diagram documents working rules; it is not a live orchestration engine.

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
