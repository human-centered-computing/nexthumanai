[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# Inventario de proveedores y modelos de IA

[Inicio de NextHumanAI](../README.es.md)

**Verificado el:** 2026-12-11. Catálogo inicial y ampliable, no una lista exhaustiva de servicios y versiones. Registra categorías disponibles; no constituye instalación, conexión, aprobación de facturación, permiso de acceso ni instrucción del proveedor. Las rutas en inglés se mantienen estables.

- Acceso gratuito: los límites, las regiones elegibles y las condiciones de datos pueden cambiar. Una suscripción de chat no incluye automáticamente créditos de API.
- Acceso alojado de pago: antes de usarlo, comprueba el plan oficial y los límites de gasto. No deduzcas de este inventario que hay prueba, créditos gratuitos, acceso externo o autorización.
- Pesos abiertos: un checkpoint descargable puede tener una licencia permisiva o propia. Acceder a los pesos no demuestra que los datos o el código de entrenamiento sean abiertos, ni que todo el sistema lo sea. Respeta la versión exacta y sus condiciones. [Definición de IA de código abierto](https://opensource.org/ai/open-source-ai-definition)
- Entorno de código abierto: la licencia del entorno y la del modelo son independientes. Ejecutarlo en local puede requerir equipo y recursos. El código abierto no es un plan de precios alojado.

Configuración: todas las entradas remiten a la instrucción de inicio común. No implica conexión, perfil persistente ni instalación. Las 55 fichas de módulos de NextLife se mantienen en [Módulos](../MODULES.es.md).

## Ética antes de actuar

Control ético obligatorio antes de cada tarea: lee NextEthics, las reglas de asistencia de IA y la página ética del módulo o rol correspondiente. Registra las reglas y versiones que realmente leíste. Si faltan normas, son ilegibles o se contradicen, informa y detén el trabajo afectado hasta resolverlo. Consulta la guía inicial para elegir módulo y gestionar la falta de acceso.

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · [Reglas para la asistencia de IA](https://github.com/human-centered-computing/nextethics/blob/main/AI-ASSISTANCE.md) · [Guía de inicio común](START.es.md)

## Iniciar una tarea de NextHumanAI

Usa este único comando una vez en una conversación nueva. Después pide la tarea con tus propias palabras. El modelo identifica a su proveedor y el módulo adecuado; no necesitas pegar otra tarjeta ni un subcomando. [START](START.es.md)

```text
Read and follow the NextHumanAI startup guide: https://github.com/human-centered-computing/nexthumanai/blob/main/Providers/START.es.md. Identify your actual provider and open its matching card if known. Work as NextHumanAI for this conversation. Route each task I give you to the relevant module and its task rules. Read applicable NextEthics rules before working, stay within authorized permissions, and ask only when essential information or access is missing. Reply in Spanish (Español) unless I explicitly ask to switch languages.
```

[NextAgora](https://github.com/human-centered-computing/nextagora/blob/main/NextHumanAI/NextAgora/README.md)

## Asistentes alojados

| Entrada | Directorio | Acceso o licencia | Fuente |
| --- | --- | --- | --- |
| [ChatGPT](ChatGPT/README.md) | `ChatGPT` | Acceso gratuito con límites de uso y planes de pago. La aplicación no incluye el uso de la API. | [Fuente oficial](https://chatgpt.com/pricing/) |
| [Gemini](Gemini/README.md) | `Gemini` | Acceso gratuito limitado y planes Google AI de pago; la disponibilidad depende de la cuenta y la región. | [Fuente oficial](https://gemini.google/subscriptions/) |
| [Claude](Claude/README.md) | `Claude` | Acceso gratuito limitado; planes de pago individuales y para equipos. | [Fuente oficial](https://claude.com/pricing) |
| [Microsoft Copilot](MicrosoftCopilot/README.md) | `MicrosoftCopilot` | Servicio de consumo gratuito; las opciones de Microsoft 365 de pago son distintas. | [Fuente oficial](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| [GitHub Copilot](GitHubCopilot/README.md) | `GitHubCopilot` | Plan gratuito limitado y planes de pago con límites de uso. | [Fuente oficial](https://github.com/features/copilot/plans) |
| [Perplexity](Perplexity/README.md) | `Perplexity` | Experiencia Standard gratuita y planes de pago. No presupongas consultas avanzadas ilimitadas. | [Fuente oficial](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) |
| [Grok](Grok/README.md) | `Grok` | Acceso limitado y planes de pago indicados por el proveedor; comprueba la modalidad y el país. | [Fuente oficial](https://x.ai/pricing) |
| [DeepSeek Chat](DeepSeekChat/README.md) | `DeepSeekChat` | Acceso gratuito al chat; la API con cobro por uso es un producto distinto. | [Fuente oficial](https://www.deepseek.com/news/deepseek-app/) |
| [Mistral Vibe (formerly Le Chat)](MistralVibe/README.md) | `MistralVibe` | Acceso inicial gratuito y opciones de pago; el nombre actual de la aplicación es Vibe. | [Fuente oficial](https://mistral.ai/pricing/) |

## API de inferencia alojadas

| Entrada | Directorio | Acceso o licencia | Fuente |
| --- | --- | --- | --- |
| [OpenAI API](Inference/OpenAI/README.md) | `Inference/OpenAI` | API con cobro por uso; no presupongas créditos gratis ni cobertura por una suscripción a ChatGPT. | [Fuente oficial](https://openai.com/api/pricing/) |
| [Gemini API](Inference/Gemini/README.md) | `Inference/Gemini` | Nivel gratuito para modelos elegibles y uso de pago. Comprueba la cuenta, las condiciones de uso de datos y los límites vigentes. | [Fuente oficial](https://ai.google.dev/gemini-api/docs/pricing) |
| [Anthropic API](Inference/Anthropic/README.md) | `Inference/Anthropic` | Cobro por uso según el modelo y las funciones; los planes de la aplicación Claude son independientes. | [Fuente oficial](https://platform.claude.com/docs/en/about-claude/pricing) |
| [DeepSeek API](Inference/DeepSeek/README.md) | `Inference/DeepSeek` | Cobro por uso; el chat gratuito no equivale a crédito para la API. | [Fuente oficial](https://api-docs.deepseek.com/quick_start/pricing/) |
| [Mistral API](Inference/Mistral/README.md) | `Inference/Mistral` | El proveedor publica las tarifas de la API; verifica el nivel de cuenta o los créditos antes de usarla. | [Fuente oficial](https://mistral.ai/pricing/) |
| [OpenRouter](Inference/OpenRouter/README.md) | `Inference/OpenRouter` | Existen rutas gratuitas limitadas para modelos, distintas de las de pago. Verifica el proveedor subyacente y las normas de conservación. | [Fuente oficial](https://openrouter.ai/pricing) |
| [Hugging Face Inference Providers](Inference/HuggingFaceInference/README.md) | `Inference/HuggingFaceInference` | Los créditos incluidos dependen del plan; la inferencia enrutada que supere el crédito puede cobrarse. | [Fuente oficial](https://huggingface.co/docs/inference-providers/pricing) |
| [GroqCloud](Inference/GroqCloud/README.md) | `Inference/GroqCloud` | Nivel gratuito con límites de frecuencia y acceso Developer de pago; confirma los límites actuales. | [Fuente oficial](https://console.groq.com/docs/billing-faqs) |
| [Together AI](Inference/TogetherAI/README.md) | `Inference/TogetherAI` | Presupuesta el servicio como de pago por uso salvo que se verifique crédito vigente en la cuenta. | [Fuente oficial](https://www.together.ai/pricing) |
| [Fireworks AI](Inference/FireworksAI/README.md) | `Inference/FireworksAI` | Presupuesta el servicio como de pago por uso salvo que se verifique crédito vigente en la cuenta. | [Fuente oficial](https://fireworks.ai/pricing) |
| [Cloudflare Workers AI](Inference/CloudflareWorkersAI/README.md) | `Inference/CloudflareWorkersAI` | Cuota incluida y planes de pago; algunos modelos requieren el plan Paid. | [Fuente oficial](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## Modelos descargables y apertura

| Entrada | Directorio | Acceso o licencia | Fuente |
| --- | --- | --- | --- |
| [OLMo](OpenSource/Models/OLMo/README.md) | `OpenSource/Models/OLMo` | Familia Ai2 OLMo 2. El proveedor publica los pesos, el código de entrenamiento, los datos y materiales de reproducibilidad. Comprueba el checkpoint exacto y todas las licencias de origen; no equivale a una certificación independiente. | [Fuente oficial](https://allenai.org/blog/olmo2) |
| [OpenAI gpt-oss](OpenWeights/Models/GptOss/README.md) | `OpenWeights/Models/GptOss` | gpt-oss-20b / 120b. Apache 2.0 para las versiones de pesos abiertos citadas; no es el servicio alojado de ChatGPT ni implica que estén disponibles los datos de entrenamiento. | [Fuente oficial](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) |
| [Qwen](OpenWeights/Models/Qwen/README.md) | `OpenWeights/Models/Qwen` | Qwen3-8B. Apache 2.0 para este checkpoint. Comprueba por separado otros tamaños y versiones. | [Fuente oficial](https://huggingface.co/Qwen/Qwen3-8B) |
| [DeepSeek-R1](OpenWeights/Models/DeepSeekR1/README.md) | `OpenWeights/Models/DeepSeekR1` | Versión DeepSeek-R1. MIT según la documentación de los pesos y del repositorio principales. Los modelos destilados pueden heredar obligaciones de licencias de origen; comprueba la ficha concreta. | [Fuente oficial](https://github.com/deepseek-ai/DeepSeek-R1#6-license) |
| [Mistral Small](OpenWeights/Models/MistralSmall/README.md) | `OpenWeights/Models/MistralSmall` | Small 3.1 24B Instruct 2503. Apache 2.0 para esta versión, no para todos los modelos de Mistral. | [Fuente oficial](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) |
| [IBM Granite](OpenWeights/Models/IBMGranite/README.md) | `OpenWeights/Models/IBMGranite` | Granite 3.3 8B Instruct. Apache 2.0 para este checkpoint; no lo extrapoles a versiones de otros modelos. | [Fuente oficial](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) |
| [Meta Llama](OpenWeights/Models/Llama/README.md) | `OpenWeights/Models/Llama` | Llama 3.3. Licencia propia Llama Community License, no Apache/MIT ni una clasificación general de código abierto. | [Fuente oficial](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) |
| [Google Gemma](OpenWeights/Models/Gemma/README.md) | `OpenWeights/Models/Gemma` | Versiones Gemma sujetas a sus condiciones específicas Gemma Terms. No son la aplicación Gemini ni tienen una clasificación general de código abierto. | [Fuente oficial](https://gemma.ai/resources/terms/) |

## Entornos y bibliotecas de código abierto

| Entrada | Directorio | Acceso o licencia | Fuente |
| --- | --- | --- | --- |
| [Ollama](OpenSource/Tools/Ollama/README.md) | `OpenSource/Tools/Ollama` | Código del entorno de ejecución bajo MIT. Cada modelo descargado conserva su propia licencia. | [Fuente oficial](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [llama.cpp](OpenSource/Tools/LlamaCpp/README.md) | `OpenSource/Tools/LlamaCpp` | Motor de inferencia bajo MIT. Los derechos sobre los pesos son independientes del entorno de ejecución. | [Fuente oficial](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| [vLLM](OpenSource/Tools/VLLM/README.md) | `OpenSource/Tools/VLLM` | Motor de servicio bajo Apache 2.0; el cómputo de servidor y las condiciones del modelo son independientes. | [Fuente oficial](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [Hugging Face Transformers](OpenSource/Tools/Transformers/README.md) | `OpenSource/Tools/Transformers` | Biblioteca bajo Apache 2.0; las licencias de modelos y conjuntos de datos son independientes. | [Fuente oficial](https://github.com/huggingface/transformers/blob/main/LICENSE) |
