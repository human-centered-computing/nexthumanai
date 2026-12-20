[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextHumanAI

![Next Human AI escrito con estrellas sobre dos personas que tejen hilos de distintos proveedores](assets/module-cover-constellations.webp)

NextHumanAI ofrece instrucciones independientes del proveedor para la colaboración entre personas e IA en NextLife. Este repositorio no es un motor de IA ni un conector. NextHuman define los criterios de colaboración, NextAI ofrece infraestructura técnica cuando se necesita y NextRoadmap sirve para el análisis y la planificación. Las personas conservan la responsabilidad de decidir, aprobar y publicar.

**El tejido.** Las 32 estrellas representan asistentes alojados, API, modelos descargables y herramientas locales. Su luz se convierte en hilos; las personas eligen cuáles usar y qué tejer. La imagen representa contribuciones posibles, no conexiones activas ni permisos.

## Primeros pasos

[Comandos](Commands/README.es.md) · [Catálogo de módulos](MODULES.es.md) · [Instrucciones comunes](AGENTS.md) · [Prueba entre proveedores](TESTING.md)

Usa este único comando una vez en una conversación nueva. Después pide la tarea con tus propias palabras. El modelo identifica a su proveedor y el módulo adecuado; no necesitas pegar otra tarjeta ni un subcomando. [START](Providers/START.es.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.es.md. Apply the published-agreement gate first. Only after your own explicit acceptance of the verified release, identify your actual provider, open its matching card if known, and work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Spanish (Español) unless I explicitly ask to switch languages.
```

### Elegir un módulo después de iniciar

Si no se indica un módulo ni una tarea, enumera primero en la respuesta los nombres de módulos verificados en el catálogo de comandos del idioma elegido. Después pregunta: **¿Con qué módulo quieres empezar?** Un enlace no sustituye a la lista. Si está incompleta, indícalo; si no puedes verificar ningún nombre, informa del problema de acceso sin adivinar.

El modelo informa qué pasos y archivos pudo verificar y si se conoce el permiso de escritura. Si no se indicó una tarea, pregunta primero qué módulo de NextLife se quiere usar. Cuando se elige, abre sus reglas éticas, fichas y comandos, y muestra opciones verificadas. No hace falta copiar un subcomando.

Ejemplo: continúa la última ronda abierta de NH-001 en NextAgora, solo como borrador. Adjunta únicamente material que puedas compartir. Un enlace de GitHub no ejecuta nada ni concede permisos.

## Cómo funciona NextHumanAI

![Diagrama del flujo de trabajo de NextHumanAI](assets/workflow.es.svg)

1. La persona define la tarea; el modelo identifica proveedor, módulo, tarea y revisión relevante.
2. Antes de actuar, consulta NextEthics, comprueba las reglas aplicables, el acceso y los permisos. Detén la parte afectada si falta una regla o hay conflicto.
3. Separa evidencias, inferencias y propuestas. Si hace falta una decisión humana, presenta opciones y espera. NextApproval registra la decisión, no la toma.
4. Indica las fuentes, las revisiones, la incertidumbre y el siguiente paso.

## Alcance

Hay tarjetas para 55 módulos de NextLife. Las rutas y los comandos copiables están en inglés. Una tarjeta no demuestra que exista una integración activa ni concede permisos. El acceso a material privado depende del repositorio correspondiente.

## Proveedores

Cada enlace abre la tarjeta de inicio del proveedor. Consulta el inventario para ver el acceso y las licencias. La tarjeta no conecta cuentas ni concede permisos. [Inventario completo](Providers/README.es.md) · [Guía de inicio común](Providers/START.es.md)

### Asistentes alojados

- [ChatGPT](Providers/ChatGPT/)
- [Gemini](Providers/Gemini/)
- [Claude](Providers/Claude/)
- [Microsoft Copilot](Providers/MicrosoftCopilot/)
- [GitHub Copilot](Providers/GitHubCopilot/)
- [Perplexity](Providers/Perplexity/)
- [Grok](Providers/Grok/)
- [DeepSeek Chat](Providers/DeepSeekChat/)
- [Mistral Vibe](Providers/MistralVibe/)

### API de inferencia alojadas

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

### Modelos descargables

- [OLMo](Providers/OpenSource/Models/OLMo/)
- [OpenAI gpt-oss](Providers/OpenWeights/Models/GptOss/)
- [Qwen](Providers/OpenWeights/Models/Qwen/)
- [DeepSeek-R1](Providers/OpenWeights/Models/DeepSeekR1/)
- [Mistral Small](Providers/OpenWeights/Models/MistralSmall/)
- [IBM Granite](Providers/OpenWeights/Models/IBMGranite/)
- [Meta Llama](Providers/OpenWeights/Models/Llama/)
- [Google Gemma](Providers/OpenWeights/Models/Gemma/)

### Entornos y bibliotecas de código abierto

- [Ollama](Providers/OpenSource/Tools/Ollama/)
- [llama.cpp](Providers/OpenSource/Tools/LlamaCpp/)
- [vLLM](Providers/OpenSource/Tools/VLLM/)
- [Hugging Face Transformers](Providers/OpenSource/Tools/Transformers/)

## La ética primero

[NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.es.md) · [Reglas para la asistencia de IA](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md)

Antes de cada tarea, lee NextEthics, sus reglas de asistencia y las reglas del módulo y el rol. Registra solo las versiones que hayas leído. Si una regla falta, no se puede leer o entra en conflicto, informa y detén el trabajo afectado.
