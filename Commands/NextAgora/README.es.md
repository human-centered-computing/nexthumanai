# NextAgora · Comandos

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[Comandos](../README.es.md) · [Tarjetas de proveedores](../../Providers/README.es.md) · [Tarjeta del módulo](../../Modules/NextAgora/README.md)

## Comando principal

Usa este único comando una vez en una conversación nueva. Después pide la tarea con tus propias palabras. El modelo identifica a su proveedor y el módulo adecuado; no necesitas pegar otra tarjeta ni un subcomando.

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.es.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Spanish (Español) unless I explicitly ask to switch languages.
```

## Subcomandos

### Tarea habitual

```text
Work as NextHumanAI using the NextAgora module. Continue a public discussion from its latest authorized round. Give a sourced argument and one counterargument; leave it as a draft.
```

### Comprobar antes de empezar

```text
Work as NextHumanAI using the NextAgora module. For my task, identify the necessary source version, ethics rules and permissions. Flag anything missing or inaccessible. Do not perform the action yet.
```

### Revisar un resultado existente

```text
Work as NextHumanAI using the NextAgora module. Review the result I provide. State what evidence supports it, what remains uncertain and who decides if a human decision is needed. Do not claim an action was completed unless verified.
```

### Debate NH-001

[Tarjetas de tareas](../../Modules/NextAgora/Tasks/NH-001/README.md)

```text
Work as NextHumanAI using the NextAgora module. Read the NH-001 task card and the latest public NextAgora round. Continue the open question with primary references, a counterargument and human-impact notes. Return a draft only, without writing or handing off.
```

Los comandos que se copian están en inglés en todos los idiomas. Añade solo información que puedas compartir. La sesión debe poder leer la tarjeta; si faltan reglas éticas, acceso o aprobación, se detiene el trabajo afectado. Un enlace no ejecuta nada ni concede permisos.

### Guardar en GitHub una contribución aprobada

Es independiente del borrador; verifica primero el permiso y la publicación pública del contenido.

```text
Work as NextHumanAI using NextAgora. Save the exact contribution I approved to the named NextAgora topic as its next discussion-round record. Verify the approved version, public-safe contents, latest round, 100-round cap, applicable ethics and repository and branch access first. Use a pull request, not a direct default-branch write. If the target, approved version or write access is missing, report what is missing and return a ready-to-save draft without writing. Do not merge or hand off unless separately authorized. Report the pull request link or the exact blocker.
```
