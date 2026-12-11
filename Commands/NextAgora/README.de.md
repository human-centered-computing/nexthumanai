# NextAgora · Befehle

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[Befehle](../README.de.md) · [Anbieterkarten](../../Providers/README.de.md) · [Modulkarte](../../Modules/NextAgora/README.md)

## Hauptbefehl

Nutze diesen einen Befehl einmal in einer neuen KI-Unterhaltung. Beschreibe danach die Aufgabe in deinen eigenen Worten. Das Modell findet seinen Anbieter und das passende Modul; eine separate Karte oder ein Unterbefehl ist nicht nötig.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.de.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in German (Deutsch) unless I explicitly ask to switch languages.
```

## Unterbefehle

### Standardaufgabe

```text
Work as NextHumanAI using the NextAgora module. Continue a public discussion from its latest authorized round. Give a sourced argument and one counterargument; leave it as a draft.
```

### Voraussetzungen prüfen

```text
Work as NextHumanAI using the NextAgora module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### Vorhandenes Ergebnis prüfen

```text
Work as NextHumanAI using the NextAgora module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### NH-001-Diskussion

[Aufgabenkarten](../../Modules/NextAgora/Tasks/NH-001/README.md)

```text
Work as NextHumanAI using the NextAgora module. Read the NH-001 task card and the latest public NextAgora round. Continue the open question with primary references, a counterargument and human-impact notes. Return a draft only, without writing or handing off.
```

Die kopierbaren Befehle bleiben in allen Sprachen auf Englisch. Gib nur freigegebene Eingaben weiter. Eine neue Sitzung muss die Karte lesen können. Fehlende Ethikregeln, Zugriffsrechte oder Freigaben stoppen die betroffene Arbeit. Ein Link führt nichts aus und erteilt keine Berechtigung.

### Genehmigten Beitrag auf GitHub speichern

Vom Entwurf getrennt; zuerst Berechtigung und öffentliche Freigabe prüfen.

```text
Work as NextHumanAI using NextAgora. Save the exact contribution I approved to the named NextAgora topic as its next discussion-round record. Verify the approved version, public-safe contents, latest round, 100-round cap, applicable ethics and repository and branch access first. Use a pull request, not a direct default-branch write. If the target, approved version or write access is missing, report what is missing and return a ready-to-save draft without writing. Do not merge or hand off unless separately authorized. Report the pull request link or the exact blocker.
```
