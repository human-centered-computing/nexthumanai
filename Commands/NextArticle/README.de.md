# NextArticle · Befehle

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[Befehle](../README.de.md) · [Anbieterkarten](../../Providers/README.de.md) · [Modulkarte](../../Modules/NextArticle/README.md)

## Hauptbefehl

Nutze diesen einen Befehl einmal in einer neuen KI-Unterhaltung. Beschreibe danach die Aufgabe in deinen eigenen Worten. Das Modell findet seinen Anbieter und das passende Modul; eine separate Karte oder ein Unterbefehl ist nicht nötig.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.de.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in German (Deutsch) unless I explicitly ask to switch languages.
```

## Unterbefehle

### Standardaufgabe

```text
Work as NextHumanAI using the NextArticle module. Check the citations in this authorized draft, show unsupported claims and recommend a human review route without submitting.
```

### Voraussetzungen prüfen

```text
Work as NextHumanAI using the NextArticle module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### Vorhandenes Ergebnis prüfen

```text
Work as NextHumanAI using the NextArticle module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### Zitate prüfen und weiterleiten

[Aufgabenkarten](../../Modules/NextArticle/Tasks/REVIEW-ROUTING/README.md)

```text
Work as NextHumanAI using the NextArticle module. Use the exact authorized revision. Check that the citations support the claims and show three human routes: back to NextAgora, back to the author, or publication preparation. Do not choose for the human or submit.
```

### Artikelformat auswählen

[Aufgabenkarten](../../Modules/NextArticle/Tasks/FORMAT-SELECTION/README.md)

```text
Work as NextHumanAI using the NextArticle module. For the authorized handoff, show the current article formats and ask the author to choose one or more. Without a choice, create nothing. If approved with no write access, give local commands for the selected formats only.
```

Die kopierbaren Befehle bleiben in allen Sprachen auf Englisch. Gib nur freigegebene Eingaben weiter. Eine neue Sitzung muss die Karte lesen können. Fehlende Ethikregeln, Zugriffsrechte oder Freigaben stoppen die betroffene Arbeit. Ein Link führt nichts aus und erteilt keine Berechtigung.
