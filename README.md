[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

**NextHumanAI** is the short name of **Human-Centered Transformation Architect AI**. See the [product name and evidence gates](NEXT-HUMAN-AI-STANDARD.md).

![Next Human AI in stars above two people weaving threads from different providers](assets/module-cover-constellations.webp)

NextHumanAI provides provider-neutral instructions for human–AI collaboration in NextLife. This repository is not an AI runtime or connector. NextHuman defines the collaboration criteria, NextAI provides technical infrastructure when needed, and NextRoadmap is for analysis and planning. People remain responsible for decisions, approvals and publication.

**The weave.** The 32 stars represent hosted assistants, APIs, downloadable models and local tools. Their light becomes thread; people choose the threads and the pattern. The cover represents possible contributions, not live connections or permissions.

## Start here

[Commands](Commands/README.md) · [Module catalog](MODULES.md) · [Common instructions](AGENTS.md) · [Cross-provider test](TESTING.md)

Use this same command once in a new AI conversation. Then ask for tasks in your own words. The model finds its provider and the appropriate module; you do not need to copy a separate card or subcommand. [START](Providers/START.md#copyable-first-instruction)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in English unless I explicitly ask to switch languages.
```

### Choose a module after startup

When no module or task is given, first print a list of module names from the localized Commands catalog in the reply itself, then ask: **Which module would you like to start with?** A link alone is not a list. If the catalog is incomplete, label the list as partial and show only confirmed names; if no names can be confirmed, report the access gap instead of guessing.

The model reports the workflow steps and catalog it could verify, what it can read, and whether writing is available or still unverified. If no module or task was specified, it asks **“Which NextLife module would you like to work in?”** After you choose, it opens that module’s ethics, task and command pages and shows verified options. Choose an option or describe your task normally; no need to copy a subcommand.

Example: Continue the last open NH-001 round in NextAgora as a draft only. Provide only inputs you are authorized to share. A GitHub link alone does not run the task or grant permissions.

## How NextHumanAI works

![Workflow and conditions for stopping](assets/workflow.svg)

1. A person describes the task. The model identifies the provider, module, task and relevant source version.
2. Before working, read NextEthics and the applicable rules, and verify access and authority. If a required rule is missing, unreadable or conflicting, stop the affected work.
3. Separate evidence, inferences and proposals. If an authorized human decision is needed, present the options and wait. NextApproval records the decision; it does not make it.
4. Report sources, versions, uncertainty and the next step.

## Human–AI working protocol

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) is the policy source. NextHumanAI may prepare a draft and explain its evidence or options. The authorized person makes the decision for the specific project, scope and exact analysis revision. An explicit approval or a recorded decision to proceed with that revision counts; an AI suggestion, stage change or passing test does not. If the decision or revision cannot be verified, report that and do not treat the draft as approved.

In the approved-analysis workflow, the authorized NextRoadmap view may automatically show the approval status and a private link to the protected source, not the analysis body. The link is subject to current project and institution access and is not authorization to publish on GitHub, merge, or deploy. NextTeach is optional learning support; it neither approves the analysis nor replaces human review. This documentation does not activate or demonstrate a live integration.

## Scope

There are working cards for 55 NextLife modules. Paths and copyable commands are in English. A module card is not proof of a live integration or permission. Private material is subject to each repository’s access controls.

## Providers

Each link opens the relevant provider's start card. See the inventory for access and license notes. Cards do not connect accounts or grant permission. [Full inventory](Providers/README.md) · [Shared start guide](Providers/START.md)

### Hosted assistants

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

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

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · [AI assistance rules](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md)

Before each task, read NextEthics, its AI assistance rules and the relevant module and role rules. Record only versions actually read. If a rule is missing, inaccessible or conflicting, report it and stop the affected work.
