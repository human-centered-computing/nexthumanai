[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# AI 提供元とモデルの一覧

[NextHumanAI ホーム](../README.ja.md)

**確認日:** 2026-12-11. 拡張可能な初期カタログであり、全サービスやモデル版を網羅したものではありません。利用可能な分類を示すもので、インストール、接続、支払い承認、アクセス権の付与、提供元の作業指示を意味しません。英語のパス名は維持されます。

- 無料サービス利用：上限、対象地域、データ利用条件は変わることがあります。チャットの契約に API クレジットが自動で含まれるわけではありません。
- 有料ホスト型サービス：利用前に公式プランと支出制限を確認してください。試用期間、無料クレジット、外部アクセスや権限をこの一覧から推定しないでください。
- 公開重み：ダウンロード可能なチェックポイントは寛容なライセンスまたは独自条件で提供されます。重みの入手可能性は、学習データ・学習コードの公開や、システム全体が開かれていることを意味しません。対象のモデル版と利用条件を確認してください。 [オープンソース AI の定義](https://opensource.org/ai/open-source-ai-definition)
- オープンソースのランタイム：実行環境とモデルのライセンスは独立しています。ローカル利用にも機器や資源が必要な場合があります。オープンソースはホスト型サービスの料金プランではありません。

設定：掲載項目はすべて共通の開始手順に従います。提供元の接続、プロファイルの永続化、ソフトウェアの導入を示しません。既存の NextLife モジュールカード 55 個は次にあります： [モジュール](../MODULES.ja.md).

## 作業前の倫理確認

各作業の前に NextEthics、AI 支援のルール、該当するモジュールや役割の倫理ページを読んでください。実際に確認したルールと版を記録します。規則が不足している、読めない、または矛盾している場合は報告し、解決まで該当作業を停止します。モジュール選択やアクセスできない場合は共通ガイドに従ってください。

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · [AI 支援のルール](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md) · [共通の開始ガイド](START.ja.md)

## NextHumanAI の作業を始める

新しい会話でこの開始コマンドを一度だけ使い、その後は自分の言葉で依頼してください。モデルが提供元とモジュールを見つけるので、別のカードやサブコマンドは不要です。 [START](START.ja.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ja.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Japanese (日本語) unless I explicitly ask to switch languages.
```

[NextAgora](https://github.com/human-centered-computing/nextagora/blob/main/NextHumanAI/NextAgora/README.md)

## ホスト型アシスタント

| 項目 | ディレクトリ | アクセスまたはライセンス | 出典 |
| --- | --- | --- | --- |
| [ChatGPT](ChatGPT/README.md) | `ChatGPT` | 利用上限のある無料アクセスと有料プラン。アプリの利用に API 利用は含まれない。 | [公式情報](https://chatgpt.com/pricing/) |
| [Gemini](Gemini/README.md) | `Gemini` | 制限付きの無料アクセスと有料 Google AI プラン。アカウントと地域によって利用可否が異なる。 | [公式情報](https://gemini.google/subscriptions/) |
| [Claude](Claude/README.md) | `Claude` | 制限付きの無料アクセスと、有料の個人・チーム向けプラン。 | [公式情報](https://claude.com/pricing) |
| [Microsoft Copilot](MicrosoftCopilot/README.md) | `MicrosoftCopilot` | 一般利用者向け無料サービス。有料の Microsoft 365 オプションは別扱い。 | [公式情報](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| [GitHub Copilot](GitHubCopilot/README.md) | `GitHubCopilot` | 制限付きの無料プランと、利用上限付きの有料プラン。 | [公式情報](https://github.com/features/copilot/plans) |
| [Perplexity](Perplexity/README.md) | `Perplexity` | 無料の Standard 利用と有料プラン。高度なクエリを無制限に使えるとは限らない。 | [公式情報](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) |
| [Grok](Grok/README.md) | `Grok` | 提供元が示す制限付きアクセスと有料プラン。利用するサービス窓口と国を確認する。 | [公式情報](https://x.ai/pricing) |
| [DeepSeek Chat](DeepSeekChat/README.md) | `DeepSeekChat` | 無料のチャット利用。従量制 API は別製品。 | [公式情報](https://www.deepseek.com/news/deepseek-app/) |
| [Mistral Vibe (formerly Le Chat)](MistralVibe/README.md) | `MistralVibe` | 無料アクセスと有料プランの選択肢。現在のアプリ名は Vibe。 | [公式情報](https://mistral.ai/pricing/) |

## ホスト型推論 API

| 項目 | ディレクトリ | アクセスまたはライセンス | 出典 |
| --- | --- | --- | --- |
| [OpenAI API](Inference/OpenAI/README.md) | `Inference/OpenAI` | 従量制の API 料金。無料クレジットや ChatGPT の契約への付帯を前提にしない。 | [公式情報](https://openai.com/api/pricing/) |
| [Gemini API](Inference/Gemini/README.md) | `Inference/Gemini` | 対象モデルの無料枠と有料利用。アカウント、データ利用条件、現在の上限を確認する。 | [公式情報](https://ai.google.dev/gemini-api/docs/pricing) |
| [Anthropic API](Inference/Anthropic/README.md) | `Inference/Anthropic` | モデルや機能に応じた従量制料金。Claude アプリのプランは別扱い。 | [公式情報](https://platform.claude.com/docs/en/about-claude/pricing) |
| [DeepSeek API](Inference/DeepSeek/README.md) | `Inference/DeepSeek` | 従量課金。無料チャットの利用は API クレジットではない。 | [公式情報](https://api-docs.deepseek.com/quick_start/pricing/) |
| [Mistral API](Inference/Mistral/README.md) | `Inference/Mistral` | 提供元が API 料金を公開。実行前にアカウントの適用区分やクレジットを確認する。 | [公式情報](https://mistral.ai/pricing/) |
| [OpenRouter](Inference/OpenRouter/README.md) | `Inference/OpenRouter` | モデルへの制限付き無料経路と、別の有料経路がある。実際の提供元とデータ保存ルールを確認する。 | [公式情報](https://openrouter.ai/pricing) |
| [Hugging Face Inference Providers](Inference/HuggingFaceInference/README.md) | `Inference/HuggingFaceInference` | 付属クレジットはプランに依存し、超過した経由推論は課金される場合がある。 | [公式情報](https://huggingface.co/docs/inference-providers/pricing) |
| [GroqCloud](Inference/GroqCloud/README.md) | `Inference/GroqCloud` | レート制限付き無料枠と有料 Developer アクセス。現行の制限を確認する。 | [公式情報](https://console.groq.com/docs/billing-faqs) |
| [Together AI](Inference/TogetherAI/README.md) | `Inference/TogetherAI` | アカウントの現在のクレジットを確認できない限り、有料・従量制として予算を見積もる。 | [公式情報](https://www.together.ai/pricing) |
| [Fireworks AI](Inference/FireworksAI/README.md) | `Inference/FireworksAI` | アカウントの現在のクレジットを確認できない限り、有料・従量制として予算を見積もる。 | [公式情報](https://fireworks.ai/pricing) |
| [Cloudflare Workers AI](Inference/CloudflareWorkersAI/README.md) | `Inference/CloudflareWorkersAI` | 付属利用枠と有料プラン。一部モデルには Paid プランが必要。 | [公式情報](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## ダウンロード可能なモデルと公開範囲

| 項目 | ディレクトリ | アクセスまたはライセンス | 出典 |
| --- | --- | --- | --- |
| [OLMo](OpenSource/Models/OLMo/README.md) | `OpenSource/Models/OLMo` | Ai2 OLMo 2 ファミリー。提供元は重み、学習コード、データ、再現用資料を公開している。対象チェックポイントと上流の全ライセンスを確認する。独立した適合認証を示すものではない。 | [公式情報](https://allenai.org/blog/olmo2) |
| [OpenAI gpt-oss](OpenWeights/Models/GptOss/README.md) | `OpenWeights/Models/GptOss` | gpt-oss-20b / 120b。指定の公開重み版は Apache 2.0。ホスト型 ChatGPT と同じ製品ではなく、学習データが利用可能であることも示さない。 | [公式情報](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) |
| [Qwen](OpenWeights/Models/Qwen/README.md) | `OpenWeights/Models/Qwen` | Qwen3-8B。このチェックポイントは Apache 2.0。他のサイズと版は個別に確認する。 | [公式情報](https://huggingface.co/Qwen/Qwen3-8B) |
| [DeepSeek-R1](OpenWeights/Models/DeepSeekR1/README.md) | `OpenWeights/Models/DeepSeekR1` | DeepSeek-R1 版。主たる重みとリポジトリは文書上 MIT。蒸留版には上流モデルのライセンス義務が残る場合があるため、該当カードを確認する。 | [公式情報](https://github.com/deepseek-ai/DeepSeek-R1#6-license) |
| [Mistral Small](OpenWeights/Models/MistralSmall/README.md) | `OpenWeights/Models/MistralSmall` | Small 3.1 24B Instruct 2503。この版は Apache 2.0。全 Mistral モデルに適用されるものではない。 | [公式情報](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) |
| [IBM Granite](OpenWeights/Models/IBMGranite/README.md) | `OpenWeights/Models/IBMGranite` | Granite 3.3 8B Instruct。このチェックポイントは Apache 2.0。他のモデルの版に一般化しない。 | [公式情報](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) |
| [Meta Llama](OpenWeights/Models/Llama/README.md) | `OpenWeights/Models/Llama` | Llama 3.3。独自の Llama Community License が適用され、Apache/MIT でも一律のオープンソース分類でもない。 | [公式情報](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) |
| [Google Gemma](OpenWeights/Models/Gemma/README.md) | `OpenWeights/Models/Gemma` | Gemma の各版は独自の Gemma Terms に従う。Gemini アプリではなく、一律にオープンソースと分類するものでもない。 | [公式情報](https://gemma.ai/resources/terms/) |

## オープンソースの実行環境とライブラリ

| 項目 | ディレクトリ | アクセスまたはライセンス | 出典 |
| --- | --- | --- | --- |
| [Ollama](OpenSource/Tools/Ollama/README.md) | `OpenSource/Tools/Ollama` | ランタイムコードは MIT。ダウンロードしたモデルにはそれぞれ元のライセンスが適用される。 | [公式情報](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [llama.cpp](OpenSource/Tools/LlamaCpp/README.md) | `OpenSource/Tools/LlamaCpp` | MIT の推論エンジン。重みの利用権はランタイムと別扱い。 | [公式情報](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| [vLLM](OpenSource/Tools/VLLM/README.md) | `OpenSource/Tools/VLLM` | Apache 2.0 の配信エンジン。サーバーの計算資源とモデルの利用条件は別扱い。 | [公式情報](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [Hugging Face Transformers](OpenSource/Tools/Transformers/README.md) | `OpenSource/Tools/Transformers` | Apache 2.0 のライブラリ。モデルとデータセットには別々のライセンスが適用される。 | [公式情報](https://github.com/huggingface/transformers/blob/main/LICENSE) |
