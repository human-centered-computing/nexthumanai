[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# AI 提供商与模型清单

[NextHumanAI 首页](../README.zh-CN.md)

**核查日期:** 2026-12-11. 这是可扩展的初步目录，不是所有服务或模型版本的完整清单。它记录可用类别，不表示已安装、已连接、已批准计费、已授权访问或提供商的操作指令。英文路径保持稳定。

- 免费访问：用量、适用地区和数据条款可能变动。聊天订阅不自动包含 API 额度。
- 付费托管访问：使用前查阅官方方案和支出限制。不要从本清单推定存在试用、免费额度、外部访问或授权。
- 开放权重：可下载的检查点可使用宽松许可或自定义许可。仅能取得权重不代表训练数据和代码开放，也不代表系统完全开放。请遵循确切模型版本及其条款。 [开源 AI 定义](https://opensource.org/ai/open-source-ai-definition)
- 开源运行环境：运行时许可证与模型许可证相互独立。本地运行仍可能需要设备和资源。开源不是托管收费方案。

配置：所有条目指向同一份启动说明。这并不表示已连接提供商、保留配置文件或安装软件。现有的 55 张 NextLife 模块卡见 [模块](../MODULES.zh-CN.md).

## 工作前的伦理检查

每项任务前都必须检查：阅读 NextEthics、AI 辅助规则和相关模块或角色的伦理页面。记录实际读过的规则与版本。如规则缺失、无法阅读或冲突，应报告问题并暂停受影响的工作，直到解决。使用通用入门指南选择模块并处理缺少访问权限的情况。

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · [AI 辅助规则](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md) · [通用入门指南](START.zh-CN.md)

## 开始 NextHumanAI 任务

每个新会话只需使用一次此命令，然后用自己的话描述任务。模型会查找实际供应商和对应模块，无需另外粘贴卡片或子命令。 [START](START.zh-CN.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.zh-CN.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Simplified Chinese (简体中文) unless I explicitly ask to switch languages.
```

[NextAgora](https://github.com/human-centered-computing/nextagora/blob/main/NextHumanAI/NextAgora/README.md)

## 托管助手

| 条目 | 目录 | 访问或许可证 | 来源 |
| --- | --- | --- | --- |
| [ChatGPT](ChatGPT/README.md) | `ChatGPT` | 提供限量免费使用及付费方案。应用访问权限不包含 API 用量。 | [官方来源](https://chatgpt.com/pricing/) |
| [Gemini](Gemini/README.md) | `Gemini` | 提供限量免费访问和 Google AI 付费方案；可用性取决于账号和地区。 | [官方来源](https://gemini.google/subscriptions/) |
| [Claude](Claude/README.md) | `Claude` | 提供限量免费访问，以及付费个人和团队方案。 | [官方来源](https://claude.com/pricing) |
| [Microsoft Copilot](MicrosoftCopilot/README.md) | `MicrosoftCopilot` | 面向个人用户的免费服务；付费 Microsoft 365 选项是独立产品。 | [官方来源](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| [GitHub Copilot](GitHubCopilot/README.md) | `GitHubCopilot` | 提供限量免费方案，以及有用量上限的付费方案。 | [官方来源](https://github.com/features/copilot/plans) |
| [Perplexity](Perplexity/README.md) | `Perplexity` | 提供免费 Standard 体验和付费方案。不要假定可以无限使用高级查询。 | [官方来源](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) |
| [Grok](Grok/README.md) | `Grok` | 提供商列出了有限访问及付费方案；请核对具体服务入口和所在国家。 | [官方来源](https://x.ai/pricing) |
| [DeepSeek Chat](DeepSeekChat/README.md) | `DeepSeekChat` | 免费聊天入口；按量计费的 API 是独立产品。 | [官方来源](https://www.deepseek.com/news/deepseek-app/) |
| [Mistral Vibe (formerly Le Chat)](MistralVibe/README.md) | `MistralVibe` | 有免费入口和付费方案；当前应用名为 Vibe。 | [官方来源](https://mistral.ai/pricing/) |

## 托管推理 API

| 条目 | 目录 | 访问或许可证 | 来源 |
| --- | --- | --- | --- |
| [OpenAI API](Inference/OpenAI/README.md) | `Inference/OpenAI` | API 按量计费；不要假定有免费额度或 ChatGPT 订阅包含 API。 | [官方来源](https://openai.com/api/pricing/) |
| [Gemini API](Inference/Gemini/README.md) | `Inference/Gemini` | 符合条件的模型有免费层，也有付费用量。请核对账号、数据使用条款和当前限制。 | [官方来源](https://ai.google.dev/gemini-api/docs/pricing) |
| [Anthropic API](Inference/Anthropic/README.md) | `Inference/Anthropic` | 按模型和功能计量收费；Claude 应用方案单独计算。 | [官方来源](https://platform.claude.com/docs/en/about-claude/pricing) |
| [DeepSeek API](Inference/DeepSeek/README.md) | `Inference/DeepSeek` | 按量计费；免费聊天访问不等于 API 额度。 | [官方来源](https://api-docs.deepseek.com/quick_start/pricing/) |
| [Mistral API](Inference/Mistral/README.md) | `Inference/Mistral` | 提供商公布 API 费率；运行之前核对适用的账号层级或额度。 | [官方来源](https://mistral.ai/pricing/) |
| [OpenRouter](Inference/OpenRouter/README.md) | `Inference/OpenRouter` | 有少量免费模型路由及独立付费路由。核查实际提供商及数据保留规则。 | [官方来源](https://openrouter.ai/pricing) |
| [Hugging Face Inference Providers](Inference/HuggingFaceInference/README.md) | `Inference/HuggingFaceInference` | 随附额度取决于方案；经路由的推理超出额度后可能收费。 | [官方来源](https://huggingface.co/docs/inference-providers/pricing) |
| [GroqCloud](Inference/GroqCloud/README.md) | `Inference/GroqCloud` | 提供限速免费层及付费 Developer 访问；请核实当前限制。 | [官方来源](https://console.groq.com/docs/billing-faqs) |
| [Together AI](Inference/TogetherAI/README.md) | `Inference/TogetherAI` | 除非已核实账号现有额度，否则按付费、按量方案编制预算。 | [官方来源](https://www.together.ai/pricing) |
| [Fireworks AI](Inference/FireworksAI/README.md) | `Inference/FireworksAI` | 除非已核实账号现有额度，否则按付费、按量方案编制预算。 | [官方来源](https://fireworks.ai/pricing) |
| [Cloudflare Workers AI](Inference/CloudflareWorkersAI/README.md) | `Inference/CloudflareWorkersAI` | 提供随附配额及付费方案；部分模型须使用 Paid 方案。 | [官方来源](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## 可下载模型与开放性

| 条目 | 目录 | 访问或许可证 | 来源 |
| --- | --- | --- | --- |
| [OLMo](OpenSource/Models/OLMo/README.md) | `OpenSource/Models/OLMo` | Ai2 OLMo 2 系列。提供商发布权重、训练代码、数据及可复现材料。核查特定检查点及所有上游许可证；这不代表独立合规认证。 | [官方来源](https://allenai.org/blog/olmo2) |
| [OpenAI gpt-oss](OpenWeights/Models/GptOss/README.md) | `OpenWeights/Models/GptOss` | gpt-oss-20b / 120b。指定开放权重版本采用 Apache 2.0；它不同于托管的 ChatGPT 服务，也不表示训练数据可用。 | [官方来源](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) |
| [Qwen](OpenWeights/Models/Qwen/README.md) | `OpenWeights/Models/Qwen` | Qwen3-8B。此检查点采用 Apache 2.0；其他规模及发行版须分别核查。 | [官方来源](https://huggingface.co/Qwen/Qwen3-8B) |
| [DeepSeek-R1](OpenWeights/Models/DeepSeekR1/README.md) | `OpenWeights/Models/DeepSeekR1` | DeepSeek-R1 发行版。据文档，主要权重及仓库采用 MIT。蒸馏模型可能受上游许可义务约束；请核对相应模型卡。 | [官方来源](https://github.com/deepseek-ai/DeepSeek-R1#6-license) |
| [Mistral Small](OpenWeights/Models/MistralSmall/README.md) | `OpenWeights/Models/MistralSmall` | Small 3.1 24B Instruct 2503。Apache 2.0 适用于此发行版，不是所有 Mistral 模型的许可证。 | [官方来源](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) |
| [IBM Granite](OpenWeights/Models/IBMGranite/README.md) | `OpenWeights/Models/IBMGranite` | Granite 3.3 8B Instruct。Apache 2.0 适用于此检查点；不要将其推广到不相关的版本。 | [官方来源](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) |
| [Meta Llama](OpenWeights/Models/Llama/README.md) | `OpenWeights/Models/Llama` | Llama 3.3。采用专有 Llama Community License，不是 Apache/MIT，也不代表一律属于开源。 | [官方来源](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) |
| [Google Gemma](OpenWeights/Models/Gemma/README.md) | `OpenWeights/Models/Gemma` | Gemma 发行版受专门的 Gemma Terms 约束；并非 Gemini 应用，也不代表一律属于开源。 | [官方来源](https://gemma.ai/resources/terms/) |

## 开源运行环境与库

| 条目 | 目录 | 访问或许可证 | 来源 |
| --- | --- | --- | --- |
| [Ollama](OpenSource/Tools/Ollama/README.md) | `OpenSource/Tools/Ollama` | 运行时代码采用 MIT；每个下载的模型保留自身许可。 | [官方来源](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [llama.cpp](OpenSource/Tools/LlamaCpp/README.md) | `OpenSource/Tools/LlamaCpp` | 采用 MIT 的推理引擎；权重使用权与运行时相互独立。 | [官方来源](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| [vLLM](OpenSource/Tools/VLLM/README.md) | `OpenSource/Tools/VLLM` | 采用 Apache 2.0 的推理服务引擎；服务器算力及模型使用条款单独计算。 | [官方来源](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [Hugging Face Transformers](OpenSource/Tools/Transformers/README.md) | `OpenSource/Tools/Transformers` | 采用 Apache 2.0 的库；模型许可证与数据集许可证相互独立。 | [官方来源](https://github.com/huggingface/transformers/blob/main/LICENSE) |
