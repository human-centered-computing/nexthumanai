[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![Next Human AI in Sternen über zwei Menschen, die Fäden verschiedener Anbieter verweben](assets/module-cover-constellations.webp)

NextHumanAI bietet anbieterunabhängige Arbeitsanweisungen für die Zusammenarbeit von Menschen und KI in NextLife. Dieses Repository enthält keine KI-Laufzeit und keinen Konnektor. NextHuman definiert die Maßstäbe der Zusammenarbeit, NextAI bietet bei Bedarf technische Infrastruktur und NextRoadmap dient der Analyse und Planung. Menschen tragen die Verantwortung für Entscheidungen, Genehmigungen und Veröffentlichungen.

**Das Gewebe.** 32 Sterne stehen für gehostete Assistenten, APIs, herunterladbare Modelle und lokale Werkzeuge. Ihr Licht wird zu Fäden. Die Menschen entscheiden, welche Fäden sie benutzen und was sie daraus weben. Das Bild steht für mögliche Beiträge, nicht für Live-Verbindungen oder Berechtigungen.

## Erste Schritte

[Befehle](Commands/README.de.md) · [Modulkatalog](MODULES.de.md) · [Allgemeine Anweisungen](AGENTS.md) · [Anbietertest](TESTING.md)

Nutze diesen einen Befehl einmal in einer neuen KI-Unterhaltung. Beschreibe danach die Aufgabe in deinen eigenen Worten. Das Modell findet seinen Anbieter und das passende Modul; eine separate Karte oder ein Unterbefehl ist nicht nötig. [START](Providers/START.de.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.de.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in German (Deutsch) unless I explicitly ask to switch languages.
```

### Modulauswahl nach dem Start

Wenn kein Modul und keine Aufgabe genannt wurden, liste zuerst die im lokalisierten Commands-Katalog bestätigten Modulnamen direkt in der Antwort auf. Frage danach: **Mit welchem Modul möchtest du beginnen?** Ein Link allein ist keine Liste. Kennzeichne eine unvollständige Liste; wenn du keinen Namen bestätigen kannst, melde das Zugriffsproblem.

Das Modell meldet geprüfte Ablaufpunkte, Katalog, Lesezugriff und Schreibstatus. Fehlt ein konkreter Auftrag, fragt es zuerst nach dem gewünschten NextLife-Modul. Danach öffnet es dessen Ethik-, Aufgaben- und Befehlsseiten und zeigt geprüfte Optionen. Ein Unterbefehl muss nicht kopiert werden.

Beispiel: Setze die letzte offene Runde von NH-001 in NextAgora als Entwurf fort. Übermittle nur freigegebene Inhalte. Ein GitHub-Link allein führt nichts aus und erteilt keine Berechtigung.

## So arbeitet NextHumanAI

![Arbeitsablauf und Gründe zum Anhalten](assets/workflow.de.svg)

1. Der Mensch erteilt den Auftrag; die KI ermittelt Anbieter, Modul, Aufgabe und relevante Version.
2. Vor der Arbeit NextEthics und die einschlägigen Regeln lesen sowie Zugriff und Befugnis prüfen. Bei fehlender oder widersprüchlicher Regel die betroffene Arbeit anhalten.
3. Belege, Schlussfolgerungen und Vorschläge trennen. Wenn eine menschliche Entscheidung nötig ist, Optionen vorlegen und warten. NextApproval dokumentiert die Entscheidung, trifft sie aber nicht.
4. Quellen, Version, Unsicherheiten und den nächsten Schritt nennen.

## Umfang

Es gibt Arbeitskarten für 55 NextLife-Module. Pfade und kopierbare Befehle sind englisch. Eine Modulkarte belegt weder eine laufende Integration noch eine Berechtigung. Für private Inhalte gelten die Zugriffsrechte des jeweiligen Repositorys.

## Anbieter

Die Links öffnen die jeweilige Startkarte. Zugriff und Lizenzen stehen im Verzeichnis. Eine Karte verbindet kein Konto und erteilt keine Berechtigung. [Vollständiges Verzeichnis](Providers/README.de.md) · [Gemeinsamer Einstieg](Providers/START.de.md)

### Gehostete Assistenten

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### Gehostete Inferenz-APIs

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

### Herunterladbare Modelle

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### Open-Source-Laufzeiten und Bibliotheken

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## Ethik zuerst

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.de.md) · [Regeln für KI-Unterstützung](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.de.md)

Vor jeder Aufgabe NextEthics, die Regeln für KI-Unterstützung und die zutreffenden Modul- und Rollenregeln lesen. Nur tatsächlich konsultierte Versionen dokumentieren. Fehlende, unlesbare oder widersprüchliche Regeln melden und die betroffene Arbeit anhalten.
