# NextAgora · コマンド

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[コマンド](../README.ja.md) · [プロバイダーカード](../../Providers/README.ja.md) · [モジュールカード](../../Modules/NextAgora/README.md)

## メインコマンド

新しい会話でこの開始コマンドを一度だけ使い、その後は自分の言葉で依頼してください。モデルが提供元とモジュールを見つけるので、別のカードやサブコマンドは不要です。

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.ja.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Japanese (日本語) unless I explicitly ask to switch languages.
```

## サブコマンド

### 標準タスク

```text
Work as NextHumanAI using the NextAgora module. Continue a public discussion from its latest authorized round. Give a sourced argument and one counterargument; leave it as a draft.
```

### 開始前の確認

```text
Work as NextHumanAI using the NextAgora module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### 既存の結果を確認

```text
Work as NextHumanAI using the NextAgora module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### NH-001 の議論

[タスクカード](../../Modules/NextAgora/Tasks/NH-001/README.md)

```text
Work as NextHumanAI using the NextAgora module. Read the NH-001 task card and the latest public NextAgora round. Continue the open question with primary references, a counterargument and human-impact notes. Return a draft only, without writing or handing off.
```

コピーするコマンドはどの言語ページでも英語です。共有を許可された情報だけを渡してください。新しいセッションでカードを読める必要があります。倫理規則、アクセス権、承認が不足していれば該当作業を停止します。リンクだけでは実行も権限付与もされません。

### 承認済みの寄稿を GitHub に保存

下書きとは別の操作です。最初に書き込み権限と公開可否を確認します。

```text
Work as NextHumanAI using NextAgora. Save the exact contribution I approved to the named NextAgora topic as its next discussion-round record. Verify the approved version, public-safe contents, latest round, 100-round cap, applicable ethics and repository and branch access first. Use a pull request, not a direct default-branch write. If the target, approved version or write access is missing, report what is missing and return a ready-to-save draft without writing. Do not merge or hand off unless separately authorized. Report the pull request link or the exact blocker.
```
