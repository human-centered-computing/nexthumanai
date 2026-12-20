[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![星光拼出 Next Human AI，两个人在下方把不同供应商贡献的丝线织在一起](assets/module-cover-constellations.webp)

NextHumanAI 为 NextLife 中的人机协作提供不依赖特定供应商的工作指引。本仓库既不是 AI 运行环境，也不是连接器。NextHuman 定义协作与评估标准，NextAI 按需提供技术基础设施，NextRoadmap 用于分析与规划。决策、批准和发布由人负责。

**编织.** 32 颗星代表托管助手、API、可下载模型和本地工具。星光化为丝线，由人选择用哪些线、织什么样的图案。图中展现的是可能的贡献，而不是已接通的服务或权限。

## 从这里开始

[命令](Commands/README.zh-CN.md) · [模块目录](MODULES.zh-CN.md) · [通用指引](AGENTS.md) · [跨供应商测试](TESTING.md)

每个新会话只需使用一次此命令，然后用自己的话描述任务。模型会查找实际供应商和对应模块，无需另外粘贴卡片或子命令。 [START](Providers/START.zh-CN.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.zh-CN.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Simplified Chinese (简体中文) unless I explicitly ask to switch languages.
```

### 启动后选择模块

如果用户未指定模块或任务，先在回复中列出从所选语言的命令目录核实的模块名称，再问：**你想从哪个模块开始？** 仅提供链接不算列出清单。清单不完整时请注明；若无法核实任何名称，请说明访问问题，不要猜测。

模型报告实际验证的流程步骤、目录、可读取文件和写入状态。如果没有明确任务，先询问要使用哪个 NextLife 模块。用户选择后，打开该模块的伦理规则、任务和命令页面，并显示已核验选项。无需复制子命令。

示例：继续 NextAgora 中 NH-001 最近一轮公开讨论，只输出草稿。仅提供你有权分享的材料。GitHub 链接本身不能执行任务或授予权限。

## NextHumanAI 的工作方式

![NextHumanAI 工作流程图](assets/workflow.zh-CN.svg)

1. 由人说明任务，模型确认对应的供应商、模块、任务和资料版本。
2. 开始前读取 NextEthics 和适用规则，核验访问权限。规则缺失、不可读或冲突时，暂停相关工作。
3. 区分证据、推断和建议。需要人作决定时，列出选项并等待。NextApproval 记录决定，不代替人作决定。
4. 报告来源、版本、不确定之处和下一步。

## 范围

共有 55 个 NextLife 模块的工作卡片。目录路径和可复制命令使用英文。卡片不代表已有集成或授权；私有资料仍受各仓库权限限制。

## 供应商

每个链接打开对应的入门卡片。访问和许可信息请查看完整目录。卡片不会连接账户或授予权限。 [完整目录](Providers/README.zh-CN.md) · [通用入门指南](Providers/START.zh-CN.md)

### 托管助手

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### 托管推理 API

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

### 可下载模型

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### 开源运行环境与库

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## 伦理优先

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.zh-CN.md) · [AI 辅助规则](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md)

每项任务前阅读 NextEthics、AI 辅助规则，以及适用的模块和角色规则。仅记录实际读过的版本。遇到规则缺失、无法读取或相互冲突，报告问题并暂停受影响的工作。
