# NextArticle · サブコマンド

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[メインコマンド](../README.ja.md) · [プロバイダーカード](../../../Providers/README.md) · [タスクカード](../../../Modules/NextArticle/Tasks/README.md)

サブコマンドを選び、必要なら依頼内容や使用を許可された資料を補足し、メインコマンドのすぐ下に貼り付けます。

## 標準タスク

```text
Work as NextHumanAI using the NextArticle module. Check the citations in this authorized draft, show unsupported claims and recommend a human review route without submitting.
```

## 開始前の確認

```text
Work as NextHumanAI using the NextArticle module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

## 既存の結果を確認

```text
Work as NextHumanAI using the NextArticle module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

## 引用を確認し審査先を提示

[タスクカード](../../../Modules/NextArticle/Tasks/REVIEW-ROUTING/README.md)

```text
Work as NextHumanAI using the NextArticle module. Use the exact authorized revision. Check that the citations support the claims and show three human routes: back to NextAgora, back to the author, or publication preparation. Do not choose for the human or submit.
```

## 論文形式を選択

[タスクカード](../../../Modules/NextArticle/Tasks/FORMAT-SELECTION/README.md)

```text
Work as NextHumanAI using the NextArticle module. For the authorized handoff, show the current article formats and ask the author to choose one or more. Without a choice, create nothing. If approved with no write access, give local commands for the selected formats only.
```
