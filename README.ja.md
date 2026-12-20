[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![星で描いた Next Human AI の下で、人々がさまざまな提供元から届く糸を織り込む](assets/module-cover-constellations.webp)

NextHumanAI は、NextLife で人と AI が協働するための、提供元に依存しない作業手順です。このリポジトリは AI の実行環境でも接続サービスでもありません。NextHuman は協働の評価基準、NextAI は必要に応じた技術基盤、NextRoadmap は分析と計画を担います。決定・承認・公開の責任は人にあります。

**織物.** 32 個の星はホスト型アシスタント、API、ダウンロード可能なモデル、ローカルツールを表します。星の光は糸になり、何をどう織るかは人が決めます。この絵は寄与の可能性を描いたもので、接続や権限を示すものではありません。

## はじめに

[コマンド](Commands/README.ja.md) · [モジュール一覧](MODULES.ja.md) · [共通手順](AGENTS.md) · [提供元をまたぐテスト](TESTING.md)

新しい会話でこの開始コマンドを一度だけ使い、その後は自分の言葉で依頼してください。モデルが提供元とモジュールを見つけるので、別のカードやサブコマンドは不要です。 [START](Providers/START.ja.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ja.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Japanese (日本語) unless I explicitly ask to switch languages.
```

### 開始後にモジュールを選択

モジュールも作業も指定されていない場合は、選択言語のコマンド一覧で確認したモジュール名をまず返信内に列挙し、その後で **どのモジュールから始めますか？** と尋ねます。リンクだけでは一覧の代わりになりません。一部のみ確認できた場合はその旨を明記し、何も確認できない場合は推測せずアクセスの問題を伝えます。

モデルは確認したフロー、一覧、閲覧できるファイルと書き込み状態を伝えます。依頼が明確でなければ、先に使いたい NextLife モジュールを尋ねます。選択後に倫理、タスク、コマンドの各ページを読み、確認済みの選択肢を示します。サブコマンドのコピーは不要です。

例：NextAgora の NH-001 の直近の公開ラウンドを、下書きとしてのみ続けます。共有が許可された資料だけを渡してください。GitHub のリンクだけでは実行も権限付与もされません。

## NextHumanAI の作業の流れ

![NextHumanAI の作業フロー図](assets/workflow.ja.svg)

1. 人が依頼内容を決め、AI が提供元、モジュール、タスク、対象資料の版を確認します。
2. 作業を始める前に NextEthics と適用ルールを読み、アクセス権を確認します。規則が不足したり矛盾したりする場合は該当作業を止めます。
3. 根拠、推論、提案を分けます。人の判断が必要なら選択肢を示して待ちます。NextApproval は決定を記録し、代わりに決めることはありません。
4. 出典、版、不確実な点、次の手順を伝えます。

## 対象範囲

55 の NextLife モジュールに作業カードがあります。パスとコピー用コマンドは英語です。カードは稼働中の接続や権限を示すものではありません。非公開資料には各リポジトリの権限が適用されます。

## プロバイダー

リンクを開くと、提供元ごとの開始カードが表示されます。利用条件とライセンスは一覧で確認できます。カードがアカウントを接続したり、権限を与えたりすることはありません。 [すべての提供元](Providers/README.ja.md) · [共通の開始ガイド](Providers/START.ja.md)

### ホスト型アシスタント

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### ホスト型推論 API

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

### ダウンロード可能なモデル

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### オープンソースの実行環境とライブラリ

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## 倫理を優先

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.ja.md) · [AI 支援のルール](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md)

作業ごとに NextEthics、AI 支援ルール、対象モジュールと役割の規則を読みます。実際に読んだ版だけを記録します。読めない規則や不足・矛盾があれば報告し、該当作業を中断します。
