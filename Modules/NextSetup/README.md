# NextSetup · NextHumanAI instruction profile

[Module catalog](../../MODULES.md) · [Common instructions](../../AGENTS.md) · [Commands](../../Commands/NextSetup/README.md) · [Official NextSetup](https://github.com/human-centered-computing/NextSetup) · [Official installer](https://human-centered-computing.github.io/NextSetup/)

**Mission:** Help an operator activate NextLife from a verified GitHub release, or assess a remote deployment without changing the server. NextSetup owns installation; this module supplies the provider workflow and grants no access.

## Start with your own AI

Give your AI **this page's link**. If it needs an explicit request, say: “Use NextHumanAI’s NextSetup module to help me install NextLife.” Use your existing AI conversation or start a fresh one; this link is not a local executable.

For the AI: identify your actual provider and read its card and the required NextEthics rules, then lead the operator through [installation planning](Tasks/DEFAULT.md). Unless already specified, ask the operator to select the target first: **Install on my computer** (*Kendi bilgisayarımda kur*) or **Install on a remote server** (*Uzak sunucuda kur*). For the local path, in the operator's language, ask only for information you cannot verify: **profile/institution**, **OS and Docker readiness**, and **desired local domain if the release supports changing it**. Use those answers to prepare this session’s personalized commands and show them in a copyable code block, with the expected result and what will change. Ask the operator to approve the exact install plan and target before running it. If the release supports profile review only, label it clearly and show only its official open/review command, not an installation command. The answers customize the session, not the shared repository or provider prompts. If host tools are unavailable, give the official supported command and ask for only the non-sensitive outcome, not a copy of the pairing link or password. Never represent a catalog profile as a runnable installation. For a remote server, verify only the approved target and prerequisites; provide no remote installation command unless a release explicitly supports that target and has been validated. Never request passwords, SSH private keys or tokens in chat.

## Pick an installation option

- **Self-service:** Show the operator the correct official installer, prerequisites and exact next step. The operator performs the installation.
- **AI-assisted automatic setup:** With a compatible local tool and explicit approval for the exact plan, the AI can retrieve the verified release, launch its documented entry point and carry out the routine installation steps. It must stop for missing access, a disabled institution, interactive security prompts, or changes outside the agreed scope. Without local execution access, provide self-service guidance instead. Selecting a provider or a mode alone does not approve installation.

[ChatGPT](ChatGPT/README.md) · [Gemini](Gemini/README.md) · [OpenSource](OpenSource/README.md) · [Task cards](Tasks/README.md)

A profile in public NextCatalog is a discovery record, not installation authority. Verify readiness and supported targets against the selected NextSetup release and its approved manifest. If Harran has no qualified installation package, label it **review only**; do not substitute Default or claim that the institution was installed. This repository does not run the installer by itself.
