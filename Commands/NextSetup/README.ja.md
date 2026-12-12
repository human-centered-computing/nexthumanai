[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextSetup · コマンド

[コマンド](../README.ja.md) · [モジュールカード](../../Modules/NextSetup/README.md) · [NextHumanAI](../../Providers/START.ja.md)

共通の開始ガイドを使用する。例は権限を付与しない。

最初に **自分のコンピューターにインストール** または **リモートサーバーにインストール** を選びます。検証済みのリモート版がなければ要件確認のみ行い、ローカルコマンドをリモートインストールに使用しません。

## セルフインストール

手順を利用者に示し、コマンドは実行しない。

```text
Work as NextHumanAI using the NextSetup module. Guide me through self-service installation for my selected profile and computer. Do not run commands.
```

## AI 支援の自動インストール

検証済みのリリース、対応するローカルツール、具体的な計画への承認がある場合に限り、定型のローカル作業を実行する。パッケージや権限がなければ停止する。

```text
Work as NextHumanAI using the NextSetup module. Ask whether to install on my computer or a remote server, then verify the official release, prerequisites, profile and exact target. Explain the exact changes and ask for my approval of the exact installation plan. Then run only release-supported, approved routine steps with an authorized tool and report what you actually verified.
```
