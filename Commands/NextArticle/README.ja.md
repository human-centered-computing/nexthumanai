# NextArticle · コマンド

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[コマンド](../README.ja.md) · [プロバイダーカード](../../Providers/README.ja.md) · [モジュールカード](../../Modules/NextArticle/README.md)

## メインコマンド

新しい会話でこの開始コマンドを一度だけ使い、その後は自分の言葉で依頼してください。モデルが提供元とモジュールを見つけるので、別のカードやサブコマンドは不要です。

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ja.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Japanese (日本語) unless I explicitly ask to switch languages.
```

## サブコマンド

### 標準タスク

```text
Work as NextHumanAI using the NextArticle module. Check the citations in this authorized draft, show unsupported claims and recommend a human review route without submitting.
```

### 開始前の確認

```text
Work as NextHumanAI using the NextArticle module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### 既存の結果を確認

```text
Work as NextHumanAI using the NextArticle module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### 引用を確認し審査先を提示

[タスクカード](../../Modules/NextArticle/Tasks/REVIEW-ROUTING/README.md)

```text
Work as NextHumanAI using the NextArticle module. Use the exact authorized revision. Check that the citations support the claims and show three human routes: back to NextAgora, back to the author, or publication preparation. Do not choose for the human or submit.
```

### 論文形式を選択

[タスクカード](../../Modules/NextArticle/Tasks/FORMAT-SELECTION/README.md)

```text
Work as NextHumanAI using the NextArticle module. For the authorized handoff, show the current article formats and ask the author to choose one or more. Without a choice, create nothing. If approved with no write access, give local commands for the selected formats only.
```

コピーするコマンドはどの言語ページでも英語です。共有を許可された情報だけを渡してください。新しいセッションでカードを読める必要があります。倫理規則、アクセス権、承認が不足していれば該当作業を停止します。リンクだけでは実行も権限付与もされません。
