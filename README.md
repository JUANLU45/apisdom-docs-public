# 📚 Apisdom - Documentación Oficial de APIs

<div align="center">

![Apisdom](https://img.shields.io/badge/Apisdom-APIs%20de%20IA-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Production-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**IA Profesional. Integración Simple. Resultados Reales.**

[🌐 Sitio Web](https://apisdom.com) · [📊 Dashboard](https://apisdom.com/dashboard) · [📧 Soporte](mailto:soporte@apisdom.com)

</div>

---

## 🎯 ¿Qué es Apisdom?

Apisdom ofrece APIs de inteligencia artificial listas para producción. Intégralas en minutos, sin necesidad de entrenar modelos ni gestionar infraestructura ML.

---

## 🚀 Nuestras APIs

| API | Descripción | Modelo IA | Documentación |
|-----|-------------|-----------|---------------|
| 🎭 **Sentiment API** | Detecta emociones en texto (positivo/negativo) | DistilBERT (SST-2) | [Ver docs](./docs/SENTIMENT_API.md) |
| 🛡️ **Moderation API** | Identifica contenido tóxico e inapropiado | Toxic-BERT (Jigsaw) | [Ver docs](./docs/MODERATION_API.md) |
| 📈 **Prediction API** | Predicciones de series temporales | Chronos-2 (Amazon) | [Ver docs](./docs/PREDICTION_API.md) |
| 🧲 **Recommendations API** | Búsqueda semántica y recomendaciones | all-MiniLM-L6-v2 | [Ver docs](./docs/RECOMMENDATIONS_API.md) |

---

## ⚡ Inicio Rápido (5 minutos)

### 1. Obtén tu API Key

```
1. Regístrate en https://apisdom.com
2. Ve al Dashboard
3. Copia tu API Key
```

### 2. Tu Primera Llamada

```bash
curl -X POST "https://apisdom.com/api/v1/sentiment" \
  -H "X-API-Key: TU_API_KEY_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"text": "This product is amazing!"}'
```

### 3. Respuesta

**⚠️ IMPORTANTE:** La respuesta es **ANIDADA** con dos objetos: `_metadata` y `response`.

```json
{
  "_metadata": {
    "provider": "ApisDom",
    "tagline": "Inteligencia artificial transparente",
    "website": "https://apisdom.com",
    "timestamp": "2026-01-21T10:00:00.000Z",
    "service": "Sentiment Analysis",
    "channel": "ApisDom Platform",
    "request_id": "sent_1768954704623_abc123",
    "documentation": "https://apisdom.com/documentacion"
  },
  "response": {
    "text": "This product is amazing!",
    "sentiment": "positive",
    "score": 0.9721,
    "warning": null,
    "info_message": null
  }
}
```

**Accede a los datos mediante:** `resultado['response']` o `resultado.response`

---

## 💻 Ejemplos de Código

### Python

```python
import requests

API_URL = "https://apisdom.com/api/v1/sentiment"
API_KEY = "tu_api_key_aqui"

def analizar_sentimiento(texto):
    response = requests.post(
        API_URL,
        headers={
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },
        json={"text": texto}
    )
    response.raise_for_status()
    return response.json()

# Uso
resultado = analizar_sentimiento("This product is excellent!")

# IMPORTANTE: Acceder al objeto 'response' anidado
datos = resultado['response']
print(f"Sentimiento: {datos['sentiment']}")
print(f"Confianza: {datos['score']:.0%}")
print(f"Request ID: {resultado['_metadata']['request_id']}")

# Output:
# Sentimiento: positive
# Confianza: 97%
# Request ID: sent_1768954704623_abc123
```

### JavaScript

```javascript
const API_URL = 'https://apisdom.com/api/v1/sentiment';
const API_KEY = 'tu_api_key_aqui';

async function analizarSentimiento(texto) {
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'X-API-Key': API_KEY,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ text: texto })
  });
  
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

// Uso
const resultado = await analizarSentimiento('Thank you for your help!');

// IMPORTANTE: Acceder al objeto 'response' anidado
const datos = resultado.response;
console.log(`Sentimiento: ${datos.sentiment}`);
console.log(`Confianza: ${(datos.score * 100).toFixed(0)}%`);

// Output:
// Sentimiento: positive
// Confianza: 97%
```

**📁 Más ejemplos:** Ver carpeta [`examples/`](./examples/)

---

## 📖 Documentación Completa

| Documento | Contenido |
|-----------|-----------|
| [📚 Guía General](./docs/README.md) | Autenticación, errores, buenas prácticas, cliente robusto |
| [🎭 Sentiment API](./docs/SENTIMENT_API.md) | Análisis de sentimiento - Guía completa con limitaciones |
| [🛡️ Moderation API](./docs/MODERATION_API.md) | Detección de toxicidad - 6 categorías explicadas |
| [📈 Prediction API](./docs/PREDICTION_API.md) | Series temporales con Chronos-2 - MAPE y backtesting |
| [🧲 Recommendations API](./docs/RECOMMENDATIONS_API.md) | Búsqueda semántica - Optimización de relevancia y semantic enrichment |

---

## 📊 Códigos de Estado HTTP

| Código | Estado | Significado | Solución |
|--------|--------|-------------|----------|
| 200 | ✅ Éxito | Todo correcto | Procesar respuesta |
| 400 | ❌ Request inválido | Formato JSON incorrecto | Revisar parámetros enviados |
| 401 | 🔒 No autorizado | API Key inválida o revocada | Verificar API Key en dashboard |
| 402 | 💳 Sin créditos | Créditos agotados | Consultar planes |
| 422 | ❌ Datos inválidos | Campos requeridos faltantes | Revisar campos requeridos |
| 429 | ⏱️ Rate limit | Límite de peticiones excedido | Esperar según `Retry-After` |
| 500 | 🔥 Error servidor | Error interno | Reintentar en 30s |

---

## 🔐 Autenticación

Todas las APIs usan **API Key** en el header `X-API-Key`:

```
X-API-Key: tu_api_key_aqui
```

### Seguridad

- Las API Keys son **permanentes** y están vinculadas a tu cuenta
- **NO compartas** tu API Key públicamente
- **NO la incluyas** en código público (GitHub, etc.)
- Guárdala de forma segura (variables de entorno, secrets manager)

**Obtén tu API Key:** [apisdom.com/dashboard](https://apisdom.com/dashboard)

---

## 📊 Headers Informativos

La API devuelve headers para controlar tu consumo:

| Header | Descripción |
|--------|-------------|
| `X-RateLimit-Limit` | Tu límite de peticiones por minuto |
| `X-RateLimit-Remaining` | Peticiones restantes en la ventana actual |
| `Retry-After` | Segundos a esperar si recibes 429 |

---

## ❄️ Cold Start

Para optimizar costes, los microservicios escalan a cero cuando no hay actividad.

**💡 Nota:** La primera petición puede tardar ~20 segundos. Las siguientes serán < 500ms mientras el servicio permanezca activo.

---

## 🩺 Health Checks

Verifica el estado de cada servicio (sin autenticación):

```bash
# Sentiment API
curl https://apisdom.com/api/v1/sentiment

# Moderation API
curl https://apisdom.com/api/v1/moderacion

# Prediction API
curl https://apisdom.com/api/v1/predictions

# Recommendations API
curl https://apisdom.com/api/v1/recommendations
```

Respuesta:
```json
{
  "status": "healthy",
  "service": "sentiment",
  "valid": true,
  "timestamp": "2026-01-21T10:00:00.000Z",
  "provider": "ApisDom"
}
```

---

## ⚡ Límites por Request

| API | Campo | Límite |
|-----|-------|--------|
| Sentiment | `text` | 1-5,000 caracteres |
| Moderation | `text` | 1-5,000 caracteres |
| Prediction | `dates / values` | 10-5,000 puntos |
| Prediction | `periods` | 1-365 días |
| Recommendations | `query` | 3-500 caracteres |
| Recommendations | `contents` | 1-100 items (máx 1000 chars/item) |
| Recommendations | `top_k` | 1-20 resultados |

**Nota:** Los modelos BERT procesan máximo 512 tokens. Textos más largos serán truncados con un `warning`.

---

## ❓ FAQ

<details>
<summary><b>¿Por qué la respuesta es anidada con _metadata y response?</b></summary>

Todas las APIs devuelven una estructura consistente con metadatos de tracking (`_metadata`) y el resultado útil (`response`). Esto permite rastrear peticiones y mantener compatibilidad futura sin romper código existente.

**Siempre accede a los datos así:**
```python
resultado = api_call()
datos = resultado['response']  # Aquí están tus datos
```
</details>

<details>
<summary><b>¿Qué pasa si me quedo sin créditos?</b></summary>

Recibirás error HTTP 402. Tus datos permanecen intactos. Consulta planes en [apisdom.com/pricing](https://apisdom.com/pricing).

**Importante:** Los créditos solo se consumen tras ejecutar el modelo exitosamente. Si hay error, NO se descuentan.
</details>

<details>
<summary><b>¿Por qué la primera llamada es lenta?</b></summary>

Para optimizar costes, los servicios escalan a cero cuando no hay actividad (cold start). La primera petición puede tardar ~20 segundos mientras arranca. Las siguientes serán < 500ms.
</details>

<details>
<summary><b>¿Almacenan mis datos?</b></summary>

**No.** No almacenamos el contenido de tus requests. Solo registramos métricas de uso para facturación y los metadatos de tracking (`request_id`, timestamp).
</details>

<details>
<summary><b>¿Qué modelo usa cada API?</b></summary>

- **Sentiment:** DistilBERT fine-tuned en SST-2 (binario: positive/negative)
- **Moderation:** Toxic-BERT (Jigsaw dataset - 6 categorías fijas)
- **Prediction:** Chronos-2 de Amazon Science (zero-shot forecasting)
- **Recommendations:** all-MiniLM-L6-v2 (sentence-transformers - similitud semántica)

Toda la documentación incluye transparencia técnica verificada del código fuente.
</details>

---

## 💳 Planes y Precios

Consulta los planes disponibles y precios en: [apisdom.com/pricing](https://apisdom.com/pricing)

### Sobre los Créditos

- Los créditos se descuentan **DESPUÉS** de ejecutar el modelo IA exitosamente
- Si hay un error en el procesamiento, el crédito **NO** se consume
- Cada llamada a la API consume **1 crédito**

---

## 📞 Soporte

| Canal | Para |
|-------|------|
| 📧 [soporte@apisdom.com](mailto:soporte@apisdom.com) | Dudas técnicas y soporte |
| 📚 [Documentación](./docs/README.md) | Referencia completa |
| 🐛 [Issues](https://github.com/apisdom/apisdom-docs-public/issues) | Reportar errores en docs |

---

## 🔗 Enlaces Útiles

- 🌐 [Sitio Web](https://apisdom.com)
- 📊 [Dashboard](https://apisdom.com/dashboard)
- 💳 [Planes y Precios](https://apisdom.com/pricing)
- 📧 [Contacto](mailto:soporte@apisdom.com)

---

## 📁 Estructura del Repositorio

```
apisdom-docs-public/
├── docs/                       # Documentación detallada
│   ├── README.md              # Guía general
│   ├── SENTIMENT_API.md       # API de análisis de sentimiento
│   ├── MODERATION_API.md      # API de moderación de contenido
│   ├── PREDICTION_API.md      # API de predicciones temporales
│   └── RECOMMENDATIONS_API.md # API de recomendaciones
├── examples/                  # Ejemplos de código
│   ├── python/               # Ejemplos en Python
│   └── javascript/           # Ejemplos en JavaScript
├── tests/                    # Resultados de testing
└── README.md                 # Este archivo
```

---

<div align="center">

**Apisdom** - Inteligencia Artificial Transparente

Copyright © 2026 Apisdom. Todos los derechos reservados.

**Última actualización:** Enero 2026

</div>
