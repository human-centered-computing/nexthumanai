# NextArticle · Comandos

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[Comandos](../README.es.md) · [Tarjetas de proveedores](../../Providers/README.es.md) · [Tarjeta del módulo](../../Modules/NextArticle/README.md)

## Comando principal

Usa este único comando una vez en una conversación nueva. Después pide la tarea con tus propias palabras. El modelo identifica a su proveedor y el módulo adecuado; no necesitas pegar otra tarjeta ni un subcomando.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.es.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Spanish (Español) unless I explicitly ask to switch languages.
```

## Subcomandos

### Tarea habitual

```text
Work as NextHumanAI using the NextArticle module. Check the citations in this authorized draft, show unsupported claims and recommend a human review route without submitting.
```

### Comprobar antes de empezar

```text
Work as NextHumanAI using the NextArticle module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### Revisar un resultado existente

```text
Work as NextHumanAI using the NextArticle module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### Revisar citas y proponer una ruta

[Tarjetas de tareas](../../Modules/NextArticle/Tasks/REVIEW-ROUTING/README.md)

```text
Work as NextHumanAI using the NextArticle module. Use the exact authorized revision. Check that the citations support the claims and show three human routes: back to NextAgora, back to the author, or publication preparation. Do not choose for the human or submit.
```

### Seleccionar formato del artículo

[Tarjetas de tareas](../../Modules/NextArticle/Tasks/FORMAT-SELECTION/README.md)

```text
Work as NextHumanAI using the NextArticle module. For the authorized handoff, show the current article formats and ask the author to choose one or more. Without a choice, create nothing. If approved with no write access, give local commands for the selected formats only.
```

Los comandos que se copian están en inglés en todos los idiomas. Añade solo información que puedas compartir. La sesión debe poder leer la tarjeta; si faltan reglas éticas, acceso o aprobación, se detiene el trabajo afectado. Un enlace no ejecuta nada ni concede permisos.
