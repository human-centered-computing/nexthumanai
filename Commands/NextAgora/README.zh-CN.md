# NextAgora · 命令

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[命令](../README.zh-CN.md) · [供应商卡片](../../Providers/README.zh-CN.md) · [模块卡片](../../Modules/NextAgora/README.md)

## 主命令

每个新会话只需使用一次此命令，然后用自己的话描述任务。模型会查找实际供应商和对应模块，无需另外粘贴卡片或子命令。

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.zh-CN.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Simplified Chinese (简体中文) unless I explicitly ask to switch languages.
```

## 子命令

### 常用任务

```text
Work as NextHumanAI using the NextAgora module. Continue a public discussion from its latest authorized round. Give a sourced argument and one counterargument; leave it as a draft.
```

### 开始前检查

```text
Work as NextHumanAI using the NextAgora module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### 审查已有结果

```text
Work as NextHumanAI using the NextAgora module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### NH-001 讨论

[任务卡片](../../Modules/NextAgora/Tasks/NH-001/README.md)

```text
Work as NextHumanAI using the NextAgora module. Read the NH-001 task card and the latest public NextAgora round. Continue the open question with primary references, a counterargument and human-impact notes. Return a draft only, without writing or handing off.
```

所有语言页面中可复制的命令均为英文。只提供你有权分享的信息。新会话必须能读取卡片；如果缺少伦理规则、访问权限或批准，相关工作应暂停。链接不会执行任务或授予权限。

### 将已批准的贡献保存到 GitHub

此操作与起草分开；先确认写入权限和内容是否可以公开。

```text
Work as NextHumanAI using NextAgora. Save the exact contribution I approved to the named NextAgora topic as its next discussion-round record. Verify the approved version, public-safe contents, latest round, 100-round cap, applicable ethics and repository and branch access first. Use a pull request, not a direct default-branch write. If the target, approved version or write access is missing, report what is missing and return a ready-to-save draft without writing. Do not merge or hand off unless separately authorized. Report the pull request link or the exact blocker.
```
