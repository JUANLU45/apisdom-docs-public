ApisDom | Inteligencia Artificial Transparente
📚 Documentación
IA Profesional. Integración Simple. Resultados Reales.

Bienvenido a la documentación oficial de las APIs de ApisDom. Aquí encontrarás todo lo necesario para integrar nuestros servicios de inteligencia artificial en tus aplicaciones.

Nuestras APIs
API	Descripción	Modelo
🎭 [Sentiment API]	Detecta emociones en texto (positivo/negativo)	DistilBERT (SST-2)
🛡️ [Moderation API]	Identifica contenido tóxico e inapropiado	Toxic-BERT (Jigsaw)
📈 [Prediction API]	Predicciones de series temporales	Chronos-2 (Amazon)
⚡ [Recommendations API]	Recomendaciones personalizadas por similitud semántica	all-MiniLM-L6-v2
⚡ Inicio Rápido
Paso 1: Obtén tu API Key
Regístrate en apisdom.com
Ve al Dashboard
Copia tu API Key
Paso 2: Tu Primera Llamada
curl -X POST "https://apisdom.com/api/v1/sentiment" \
  -H "X-API-Key: TU_API_KEY_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"text": "This product is amazing!"}'
Respuesta
La respuesta es ANIDADA con dos objetos principales: _metadata y response.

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
⚠️ Importante: Todas las APIs devuelven esta estructura anidada. Accede a los datos mediante resultado['response'] o resultado.response.

🔐 Autenticación
Todas las APIs requieren tu API Key en el header X-API-Key:

X-API-Key: tu_api_key_aqui
Obtener tu API Key
Inicia sesión en tu Dashboard
Ve a "API Keys"
Genera o copia tu API Key
Seguridad
Las API Keys son permanentes y están vinculadas a tu cuenta
NO compartas tu API Key públicamente
NO la incluyas en código público (GitHub, etc.)
Guárdala de forma segura (variables de entorno, secrets manager)
💳 Planes y Precios
Consulta los planes disponibles y precios actualizados en: apisdom.com/pricing

Sobre los Créditos
Los créditos se descuentan DESPUÉS de ejecutar el modelo IA exitosamente
Si hay un error en el procesamiento, el crédito NO se consume
Cada llamada a la API consume 1 crédito
📊 Headers Informativos
La API devuelve headers que te permiten controlar tu consumo programáticamente:

Header	Descripción
X-RateLimit-Limit	Tu límite de peticiones por minuto
X-RateLimit-Remaining	Peticiones restantes en la ventana actual
Retry-After	Segundos a esperar si recibes 429
❄️ Cold Start
Para optimizar costes, los microservicios de IA escalan a cero cuando no hay actividad.

💡 Nota: La primera petición puede tardar ~20 segundos mientras el servicio arranca. Las peticiones siguientes serán < 500ms mientras el servicio permanezca activo.

⚠️ Códigos de Error
Código	Estado	Significado	Solución
200	✅ Éxito	Todo correcto	Procesar respuesta
400	❌ Request inválido	Formato JSON incorrecto	Revisar parámetros enviados
401	🔒 No autorizado	API Key inválida o revocada	Verificar API Key en dashboard
402	💳 Sin créditos	Créditos agotados	Consultar planes
422	❌ Datos inválidos	Campos requeridos faltantes	Revisar campos requeridos
429	⏱️ Rate limit	Límite de peticiones excedido	Esperar según Retry-After
500	🔥 Error servidor	Error interno	Reintentar en 30s
Ejemplo de Error 402
{
  "detail": "Créditos insuficientes. Consulta planes en apisdom.com/pricing"
}
🩺 Health Checks
Cada API expone un endpoint de health check (sin autenticación):

API	Endpoint
Sentiment	GET https://apisdom.com/api/v1/sentiment
Moderation	GET https://apisdom.com/api/v1/moderacion
Prediction	GET https://apisdom.com/api/v1/predictions
Recommendations	GET https://apisdom.com/api/v1/recommendations/health
{
  "status": "healthy",
  "service": "sentiment",
  "valid": true,
  "timestamp": "2026-01-21T10:00:00.000Z",
  "provider": "ApisDom"
}
⚡ Límites por Request
API	Campo	Límite
Sentiment	text	1-5,000 caracteres
Moderation	text	1-5,000 caracteres
Prediction	dates / values	10-5,000 puntos
Prediction	periods	1-365 días
Recommendations	query	3-500 caracteres
Recommendations	contents	1-100 items (máx 1,000 chars/item)
Recommendations	top_k	1-20 resultados
Nota: Los modelos BERT procesan máximo 512 tokens. Textos más largos serán truncados y recibirás un warning en la respuesta.

💻 Ejemplos de Código
Python - Análisis de Sentimiento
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
JavaScript - Moderar Contenido
const API_URL = 'https://apisdom.com/api/v1/moderacion';
const API_KEY = 'tu_api_key_aqui';

async function moderarContenido(texto) {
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
const resultado = await moderarContenido('Thank you for your help!');

// IMPORTANTE: Acceder al objeto 'response' anidado
const datos = resultado.response;
console.log(`Es tóxico: ${datos.is_toxic}`);
console.log(`Score: ${(datos.toxicity_score * 100).toFixed(0)}%`);

// Output:
// Es tóxico: false
// Score: 2%
cURL - Predecir Serie Temporal
curl -X POST "https://apisdom.com/api/v1/predictions" \
  -H "X-API-Key: tu_api_key_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "dates": ["2024-01-01","2024-01-02","2024-01-03","2024-01-04","2024-01-05",
              "2024-01-06","2024-01-07","2024-01-08","2024-01-09","2024-01-10"],
    "values": [100,105,102,108,115,112,120,118,125,130],
    "periods": 5
  }'

# La respuesta incluye _metadata y response anidados
cURL - Obtener Recomendaciones
curl -X POST "https://apisdom.com/api/v1/recommendations" \
  -H "X-API-Key: tu_api_key_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "machine learning tutorials",
    "contents": [
      "Python ML basics for beginners",
      "JavaScript introduction and syntax",
      "Deep Learning with PyTorch guide",
      "Data Science with pandas",
      "React frontend development"
    ],
    "top_k": 3
  }'

# Respuesta: Lista de contenidos ordenados por similitud semántica
🏗️ Cliente Robusto para Producción
Este código maneja TODOS los casos de error reales que puede devolver la API:

import time
import requests
from typing import Any

class ApisDomClient:
    """
    Cliente robusto para APIs de ApisDom.
    Maneja: retry, backoff exponencial, rate limit, sin créditos.
    """
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            "X-API-Key": api_key,
            "Content-Type": "application/json"
        })
        self.base_url = "https://apisdom.com/api/v1"
    
    def _request_with_retry(
        self, 
        method: str, 
        endpoint: str, 
        json_data: dict | None = None,
        max_retries: int = 3
    ) -> dict[str, Any]:
        """Ejecuta request con reintentos y manejo de errores."""
        url = f"{self.base_url}/{endpoint}"
        
        for attempt in range(max_retries):
            try:
                response = self.session.request(
                    method, url, json=json_data, timeout=30
                )
                
                # Éxito
                if response.status_code == 200:
                    return response.json()
                
                # Sin créditos - no reintentar
                if response.status_code == 402:
                    raise CreditosInsuficientesError(
                        "Sin créditos. Consulta planes en: https://apisdom.com/pricing"
                    )
                
                # API Key inválida - no reintentar
                if response.status_code == 401:
                    raise ApiKeyInvalidaError(
                        "API Key inválida. Verifica en tu Dashboard."
                    )
                
                # Rate limit - esperar y reintentar
                if response.status_code == 429:
                    retry_after = int(response.headers.get("Retry-After", 60))
                    print(f"Rate limit. Esperando {retry_after}s...")
                    time.sleep(retry_after)
                    continue
                
                # Error servidor - backoff exponencial
                if response.status_code >= 500:
                    wait_time = (2 ** attempt) * 1
                    print(f"Error {response.status_code}. Retry en {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                
                response.raise_for_status()
                
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    wait_time = (2 ** attempt) * 2
                    print(f"Timeout. Retry en {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                raise
        
        raise Exception(f"Falló después de {max_retries} intentos")
    
    def analizar_sentimiento(self, texto: str) -> dict:
        """Analiza el sentimiento de un texto."""
        result = self._request_with_retry("POST", "sentiment", {"text": texto})
        return result['response']  # Devuelve solo los datos útiles
    
    def moderar_contenido(self, texto: str) -> dict:
        """Modera contenido para detectar toxicidad."""
        result = self._request_with_retry("POST", "moderacion", {"text": texto})
        return result['response']
    
    def predecir_serie(
        self, 
        dates: list[str], 
        values: list[float], 
        periods: int = 7
    ) -> dict:
        """Predice valores futuros de una serie temporal."""
        result = self._request_with_retry(
            "POST", 
            "predictions", 
            {"dates": dates, "values": values, "periods": periods}
        )
        return result['response']
    
    def obtener_recomendaciones(
        self,
        query: str,
        contents: list[str],
        top_k: int = 5
    ) -> dict:
        """Genera recomendaciones personalizadas por similitud semántica."""
        result = self._request_with_retry(
            "POST",
            "recommendations",
            {"query": query, "contents": contents, "top_k": top_k}
        )
        return result['response']


class CreditosInsuficientesError(Exception):
    """Error cuando no hay créditos disponibles."""
    pass


class ApiKeyInvalidaError(Exception):
    """Error cuando la API Key es inválida o está revocada."""
    pass


# Ejemplo de uso
if __name__ == "__main__":
    client = ApisDomClient("tu_api_key_aqui")
    
    # Sentiment
    sentiment = client.analizar_sentimiento("This product is great!")
    print(f"Sentimiento: {sentiment['sentiment']} ({sentiment['score']:.0%})")
    
    # Moderation
    moderation = client.moderar_contenido("Thank you for your help!")
    print(f"Es tóxico: {moderation['is_toxic']}")
    
    # Recommendations
    recommendations = client.obtener_recomendaciones(
        query="machine learning tutorials",
        contents=[
            "Python ML basics",
            "JavaScript intro",
            "Deep Learning with PyTorch"
        ],
        top_k=3
    )
    print(f"Top recomendación: {recommendations['results'][0]['item']}")
✅ Checklist Pre-Producción
Antes de ir a producción, verifica que tu aplicación:

Elemento	Descripción
☐ Maneja 401	Redirige a login o muestra error de API Key
☐ Maneja 402	Muestra mensaje "Sin créditos" en UI
☐ Maneja 429	Implementa retry con header Retry-After
☐ Maneja 500	Implementa retry con backoff exponencial
☐ Accede a response	Usa resultado['response'] para los datos
☐ API Key segura	No expuesta en código público
☐ Cachea resultados	Opcional, ahorra créditos en llamadas idénticas
☐ Revisa warning	Verifica truncamiento en textos largos
💡 Buenas Prácticas
✅ Recomendado
Implementar reintentos con backoff exponencial para errores 429/500
Cachear resultados idénticos para ahorrar créditos
Validar datos antes de enviarlos a la API
Manejar el código 402 en tu UI (mostrar mensaje al usuario)
Revisar el campo warning en las respuestas
Usar variables de entorno para la API Key
❌ Evitar
Exponer la API Key en código frontend o repositorios públicos
Ignorar los headers de rate limit
No manejar errores 402 (sin créditos)
Enviar textos sin validar longitud
📄 Documentación Detallada
API	Documentación
🎭 Sentiment	[SENTIMENT] - Guía completa
🛡️ Moderation	[MODERATION]- Guía completa
📈 Prediction	[PREDICTION] - Guía completa
⚡ Recommendations	[RECOMMENDATIONS] - Guía completa
💬 ¿Necesitas Ayuda?
📧 soporte@apisdom.com

Última actualización de documentación: Enero 2026
