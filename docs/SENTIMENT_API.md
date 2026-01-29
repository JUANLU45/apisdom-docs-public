Sentiment API (Modelo DistilBERT SST-2)
ApisDom · Inteligencia Artificial Transparente

Detecta automáticamente si un texto expresa emociones positivas o negativas utilizando el modelo DistilBERT (fine-tuned en SST-2).

⚠️ Limitaciones Conocidas (Leer antes de usar)
Modelo Binario: El modelo ha sido entrenado con críticas de cine (SST-2). Está diseñado para detectar polaridad fuerte (Positivo vs Negativo). No existe clase "neutral" nativa.
Textos Neutros/Fácticos: Debido a la naturaleza del dataset de entrenamiento, el modelo tiende a forzar una clasificación positiva o negativa incluso en textos puramente informativos (ej: "El paquete llegó hoy"). No se recomienda para clasificar textos fácticos sin carga emocional.
Idioma: Optimizado exclusivamente para Inglés. Funciona con español pero con menor precisión.
Casos de Uso Recomendados
✅ Análisis de Reviews de productos (E-commerce)
✅ Feedback de clientes (Quejas vs Felicitaciones)
✅ Moderación de comentarios polarizados

Casos de Uso NO Recomendados
❌ Clasificación de noticias o hechos objetivos
❌ Detección de sarcasmo sutil
❌ Textos que requieran clasificación "neutral"

📍 Información General
Propiedad	Valor
URL Base	https://apisdom.com/api/v1
Método	POST
Autenticación	API Key (Header X-API-Key)
Tipo de Crédito	text
Coste por llamada	1 crédito
Modelo IA	DistilBERT (fine-tuned en SST-2 - binario: solo positive/negative)
Límite de tokens	512 tokens (textos largos serán truncados)
Datos de entrenamiento	Stanford Sentiment Treebank (SST-2) - Solo reseñas de cine
📊 Headers Informativos
La API devuelve headers que te permiten controlar tu consumo:

Header	Descripción
X-RateLimit-Limit	Tu límite de peticiones por minuto
X-RateLimit-Remaining	Peticiones restantes en la ventana actual
Retry-After	Segundos a esperar si recibes 429
❄️ Cold Start
Para optimizar costes, los microservicios de IA escalan a cero cuando no hay actividad.

💡 Nota: La primera petición puede tardar más de lo normal mientras el servicio arranca. Las peticiones siguientes serán mucho más rápidas mientras el servicio permanezca activo.

💳 Planes y Precios
Consulta los planes disponibles y precios actualizados en: apisdom.com/pricing

🔐 Autenticación
Todas las peticiones requieren tu API Key en el header X-API-Key:

X-API-Key: tu_api_key_aqui
Puedes obtener tu API Key desde el panel de usuario en apisdom.com/dashboard.

📥 Endpoint: Analizar Sentimiento
POST https://apisdom.com/api/v1/sentiment
Request Body
Campo	Tipo	Requerido	Descripción
text	string	✅ Sí	Texto a analizar. Mínimo 1 carácter, máximo 5000.
Ejemplo de Request
{
  "text": "Este producto es absolutamente increíble. La calidad supera todas mis expectativas y el envío fue rapidísimo. ¡Muy recomendado!"
}
Response Exitosa (200 OK)
La respuesta es ANIDADA con dos objetos principales: _metadata y response.

{
  "_metadata": {
    "provider": "ApisDom",
    "tagline": "Inteligencia artificial transparente",
    "website": "https://apisdom.com",
    "timestamp": "2026-01-21T10:00:00.000Z",
    "service": "Sentiment Analysis",
    "channel": "ApisDom Platform",
    "request_id": "sent_1768954704623_4cj49l3",
    "documentation": "https://apisdom.com/documentacion"
  },
  "response": {
    "text": "Este producto es absolutamente increíble. La calidad supera todas mis expectativas y el envío fue rapidísimo. ¡Muy recomendado!",
    "sentiment": "positive",
    "score": 0.9847,
    "warning": null,
    "info_message": null
  }
}
Campos de la Respuesta
Nivel Raíz:

Campo	Tipo	Descripción
_metadata	object	Información del proveedor y tracking de la petición
response	object	El resultado del análisis de sentimiento
Dentro de _metadata:

Campo	Tipo	Descripción
provider	string	Siempre "ApisDom"
timestamp	string	Timestamp ISO 8601 de la petición
request_id	string	Identificador único de esta petición
service	string	Nombre del servicio ("Sentiment Analysis")
channel	string	Canal de distribución ("ApisDom Platform")
Dentro de response:

Campo	Tipo	Descripción
text	string	El texto que fue analizado
sentiment	string	Sentimiento detectado: positive o negative únicamente (modelo binario)
score	float	Confianza del modelo (0.0 a 1.0). Cuanto más cercano a 1, mayor certeza.
warning	string | null	Aviso si el texto fue truncado (textos muy largos)
info_message	string | null	Información adicional sobre el análisis
⚠️ Importante: El campo sentiment SOLO devolverá positive o negative. Este es un modelo de clasificación binaria entrenado con reseñas de cine (SST-2). No existe clase "neutral" nativa.

💻 Ejemplos de Código
Python
import requests

API_URL = "https://apisdom.com/api/v1/sentiment"
API_KEY = "tu_api_key_aqui"

def analizar_sentimiento(texto):
    """
    Analiza el sentimiento de un texto.
    
    Args:
        texto: String con el texto a analizar (máx 5000 caracteres)
    
    Returns:
        dict con _metadata y response conteniendo sentiment, score y detalles
    """
    response = requests.post(
        API_URL,
        headers={
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },
        json={"text": texto}
    )
    
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 402:
        raise Exception("Sin créditos. Consulta planes en apisdom.com/pricing")
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")

# Ejemplo de uso
resultado = analizar_sentimiento("Me encanta este servicio, funciona perfecto!")

# IMPORTANTE: Acceder a los datos dentro del objeto 'response'
datos = resultado['response']
print(f"Sentimiento: {datos['sentiment']}")
print(f"Confianza: {datos['score']:.2%}")
print(f"Request ID: {resultado['_metadata']['request_id']}")

# Output:
# Sentimiento: positive
# Confianza: 97.32%
# Request ID: sent_1768954704623_4cj49l3
JavaScript / Node.js
const API_URL = 'https://apisdom.com/api/v1/sentiment';
const API_KEY = 'tu_api_key_aqui';

async function analizarSentimiento(texto) {
  /**
   * Analiza el sentimiento de un texto.
   * @param {string} texto - Texto a analizar (máx 5000 caracteres)
   * @returns {Promise<Object>} - Resultado con _metadata y response
   */
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'X-API-Key': API_KEY,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ text: texto })
  });

  if (response.status === 402) {
    throw new Error('Sin créditos. Consulta planes en apisdom.com/pricing');
  }

  if (!response.ok) {
    throw new Error(`Error: ${response.status}`);
  }

  return response.json();
}

// Ejemplo de uso
analizarSentimiento('El producto llegó roto y nadie me ayuda')
  .then(resultado => {
    // IMPORTANTE: Acceder al objeto 'response' anidado
    const datos = resultado.response;
    console.log(`Sentimiento: ${datos.sentiment}`);
    console.log(`Confianza: ${(datos.score * 100).toFixed(2)}%`);
    console.log(`Request ID: ${resultado._metadata.request_id}`);
    // Output:
    // Sentimiento: negative
    // Confianza: 94.56%
    // Request ID: sent_1768954704623_4cj49l3
  })
  .catch(console.error);
cURL
curl -X POST "https://apisdom.com/api/v1/sentiment" \
  -H "X-API-Key: tu_api_key_aqui" \
  -H "Content-Type: application/json" \
  -d '{"text": "La atención al cliente fue excelente, resolvieron mi problema en minutos."}'

# La respuesta incluye _metadata y response anidados:
# {
#   "_metadata": { "provider": "ApisDom", "request_id": "...", ... },
#   "response": { "sentiment": "positive", "score": 0.9847, ... }
# }
PHP
<?php
$api_url = 'https://apisdom.com/api/v1/sentiment';
$api_key = 'tu_api_key_aqui';

function analizarSentimiento($texto) {
    global $api_url, $api_key;
    
    $ch = curl_init($api_url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_POST => true,
        CURLOPT_HTTPHEADER => [
            'X-API-Key: ' . $api_key,
            'Content-Type: application/json'
        ],
        CURLOPT_POSTFIELDS => json_encode(['text' => $texto])
    ]);
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    
    if ($httpCode === 402) {
        throw new Exception('Sin créditos. Consulta planes en apisdom.com/pricing');
    }
    
    return json_decode($response, true);
}

// Ejemplo de uso
$resultado = analizarSentimiento('El servicio técnico tardó mucho pero al final lo solucionaron');

// IMPORTANTE: Acceder al objeto 'response' anidado
$datos = $resultado['response'];
echo "Sentimiento: " . $datos['sentiment'] . "\n";
echo "Confianza: " . number_format($datos['score'] * 100, 2) . "%\n";
echo "Request ID: " . $resultado['_metadata']['request_id'] . "\n";

// Output:
// Sentimiento: positive
// Confianza: 62.18%
// Request ID: sent_1768954704623_4cj49l3
?>
C# / .NET
using System.Net.Http;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;

public class SentimentApiClient
{
    private readonly HttpClient _client;
    private const string API_URL = "https://apisdom.com/api/v1/sentiment";

    public SentimentApiClient(string apiKey)
    {
        _client = new HttpClient();
        _client.DefaultRequestHeaders.Add("X-API-Key", apiKey);
    }

    public async Task<SentimentApiResponse> AnalizarSentimientoAsync(string texto)
    {
        var content = new StringContent(
            JsonSerializer.Serialize(new { text = texto }),
            Encoding.UTF8,
            "application/json"
        );

        var response = await _client.PostAsync(API_URL, content);

        if (response.StatusCode == System.Net.HttpStatusCode.PaymentRequired)
        {
            throw new Exception("Sin créditos. Consulta planes en apisdom.com/pricing");
        }

        response.EnsureSuccessStatusCode();
        
        var json = await response.Content.ReadAsStringAsync();
        return JsonSerializer.Deserialize<SentimentApiResponse>(json);
    }
}

// IMPORTANTE: La respuesta es ANIDADA - necesitas estas clases
public class SentimentApiResponse
{
    [JsonPropertyName("_metadata")]
    public SentimentMetadata Metadata { get; set; }
    
    [JsonPropertyName("response")]
    public SentimentResult Response { get; set; }
}

public class SentimentMetadata
{
    [JsonPropertyName("provider")]
    public string Provider { get; set; }
    
    [JsonPropertyName("request_id")]
    public string RequestId { get; set; }
    
    [JsonPropertyName("timestamp")]
    public string Timestamp { get; set; }
}

public class SentimentResult
{
    [JsonPropertyName("text")]
    public string Text { get; set; }
    
    [JsonPropertyName("sentiment")]
    public string Sentiment { get; set; }
    
    [JsonPropertyName("score")]
    public double Score { get; set; }
    
    [JsonPropertyName("warning")]
    public string? Warning { get; set; }
    
    [JsonPropertyName("info_message")]
    public string? InfoMessage { get; set; }
}

// Ejemplo de uso
var client = new SentimentApiClient("tu_api_key_aqui");
var apiResponse = await client.AnalizarSentimientoAsync("¡Producto de primera calidad!");

// Acceder a los datos dentro del objeto Response
Console.WriteLine($"Sentimiento: {apiResponse.Response.Sentiment}");
Console.WriteLine($"Confianza: {apiResponse.Response.Score:P2}");
Console.WriteLine($"Request ID: {apiResponse.Metadata.RequestId}");

// Output:
// Sentimiento: positive
// Confianza: 99.99%
// Request ID: sent_1768954865380_hh3t7b1
📊 Casos de Uso Prácticos
1. Análisis de Reseñas de Productos
reseñas = [
    "Excelente relación calidad-precio",
    "Llegó tarde y con el embalaje dañado",
    "Hace lo que promete, nada más",
]

for reseña in reseñas:
    api_result = analizar_sentimiento(reseña)
    # Acceder al objeto 'response' anidado
    datos = api_result['response']
    print(f"'{reseña[:30]}...' → {datos['sentiment']} ({datos['score']:.0%})")

# Output (nota: el modelo tiende a alta confianza):
# 'Excelente relación calidad-pr...' → positive (99%)
# 'Llegó tarde y con el embalaje...' → negative (99%)
# 'Hace lo que promete, nada más...' → positive (87%)
# ⚠️ Nota: textos "neutros" suelen clasificarse como positive debido al modelo binario
2. Clasificación Automática de Tickets de Soporte
def priorizar_ticket(mensaje):
    """Asigna prioridad según el sentimiento del cliente."""
    api_result = analizar_sentimiento(mensaje)
    # Acceder al objeto 'response' anidado
    resultado = api_result['response']
    
    if resultado['sentiment'] == 'negative' and resultado['score'] > 0.8:
        return "🔴 URGENTE - Cliente muy insatisfecho"
    elif resultado['sentiment'] == 'negative':
        return "🟡 ALTA - Cliente insatisfecho"
    else:
        return "🟢 NORMAL"

ticket = "Llevo 3 días esperando respuesta y nadie me ayuda. Es inaceptable."
print(priorizar_ticket(ticket))
# Output: 🔴 URGENTE - Cliente muy insatisfecho
3. Dashboard de Satisfacción en Tiempo Real
async function actualizarDashboard(comentarios) {
  const apiResults = await Promise.all(
    comentarios.map(c => analizarSentimiento(c))
  );
  
  // Extraer el objeto 'response' de cada resultado de la API
  const resultados = apiResults.map(r => r.response);
  
  const stats = {
    positivos: resultados.filter(r => r.sentiment === 'positive').length,
    negativos: resultados.filter(r => r.sentiment === 'negative').length,
    promedioConfianza: resultados.reduce((a, b) => a + b.score, 0) / resultados.length
  };
  
  console.log('📊 Resumen de Satisfacción:');
  console.log(`   ✅ Positivos: ${stats.positivos}`);
  console.log(`   ❌ Negativos: ${stats.negativos}`);
  console.log(`   📊 Confianza promedio: ${(stats.promedioConfianza * 100).toFixed(1)}%`);
  
  return stats;
}
⚠️ Códigos de Error
Código	Significado	Solución
400	Texto inválido (vacío o muy largo)	Asegúrate de enviar entre 1 y 5000 caracteres
401	API Key inválida	Verifica tu API Key en el dashboard
402	Sin créditos disponibles	Consulta planes en apisdom.com/pricing
429	Límite de peticiones excedido	Espera antes de reintentar (ver headers de rate limit)
500	Error interno del servidor	Reintenta en unos segundos. Si persiste, contacta soporte
🔬 Transparencia Técnica
Política de ApisDom: Creemos que los desarrolladores merecen saber exactamente cómo funcionan las APIs que usan. Esta sección documenta los detalles técnicos verificados directamente del código fuente.

Cómo Funciona Internamente
Tu texto → Tokenización (DistilBERT) → Inferencia → Normalización → Respuesta
         ↓                           ↓             ↓
         512 tokens máx          CPU-bound      POSITIVE → positive
                                 (threadpool)   NEGATIVE → negative
Detalles Verificados del Código
Aspecto	Valor Real	Archivo Fuente
Modelo	distilbert-base-uncased-finetuned-sst-2-english	sentiment_service.py
Pipeline	sentiment-analysis de HuggingFace	sentiment_service.py
Truncamiento	512 tokens (automático)	sentiment_service.py línea 47
Labels originales	POSITIVE, NEGATIVE → normalizados a minúsculas	sentiment_service.py líneas 64-67
Clases de salida	SOLO BINARIO - positive o negative (sin neutral)	Arquitectura del modelo
Ejecución	run_in_threadpool (no bloquea async)	sentiment_service.py línea 51
⚠️ Importante: No Existe Clase Neutral Nativa
Este modelo es binario (positive/negative únicamente). Fue entrenado con el dataset SST-2 (Stanford Sentiment Treebank) que solo contiene reseñas de películas positivas y negativas. El modelo NO tiene clase "neutral".

Comportamiento observado con texto neutral:

Input: "El clima está agradable hoy" (objetivamente neutral)
Output: {"sentiment": "positive", "score": 0.9965}
El modelo fuerza una clasificación y tiende a ser muy confiado incluso con texto ambiguo
Esta es una característica conocida de las redes neuronales llamada "sobreconfianza" (ver: On Calibration of Modern Neural Networks, ICML 2017).

📝 Notas Importantes
Sobre el Modelo DistilBERT
El modelo distilbert-base-uncased-finetuned-sst-2-english está entrenado para textos en inglés y ofrece rendimiento óptimo en este idioma.

Limitaciones conocidas:

⚠️ Modelo solo binario: Devuelve positive o negative - NO existe clase neutral
El modelo fue entrenado con reseñas de cine (dataset SST-2, ~11,855 ejemplos)
Puede no generalizar bien a otros dominios (redes sociales, texto técnico, etc.)
Sarcasmo e ironía pueden ser mal interpretados
Sobreconfianza: Los scores tienden a ser muy altos (>95%) incluso para texto ambiguo
Texto neutral/fáctico típicamente se clasifica como "positive" con alta confianza
Mejores casos de uso:

Reseñas de productos (similar a datos de entrenamiento)
Feedback de clientes con sentimiento claro
Clasificación de tickets de soporte (positivo vs negativo)
No recomendado para:

Detectar declaraciones verdaderamente neutrales/fácticas
Sentimiento financiero o de noticias (dominio diferente)
Análisis emocional con matices
Sobre el Truncamiento de Texto
El modelo BERT tiene un límite de 512 tokens (~400 palabras). Si tu texto es más largo:

Se analizarán los primeros 512 tokens
Recibirás un warning en la respuesta indicando el truncamiento
El análisis seguirá siendo válido pero parcial
Recomendación: Para textos largos, divídelos en párrafos y analiza cada uno por separado.

Sobre el Tiempo de Respuesta
La primera petición tras inactividad puede tardar ~20 segundos (cold start). Una vez activo, las respuestas son < 500ms.

💬 ¿Necesitas Ayuda?
📧 soporte@apisdom.com

⚖️ Aviso Legal
Nota de Transparencia: Esta API utiliza el modelo de código abierto distilbert-base-uncased-finetuned-sst-2-english de Hugging Face. Los resultados reflejan las capacidades y limitaciones inherentes del modelo, el cual fue entrenado exclusivamente con el dataset SST-2 (críticas de cine en inglés). ApisDom no modifica ni re-entrena el modelo base; proporcionamos una interfaz optimizada para su consumo vía API.

Los scores de confianza (0.0-1.0) representan la certeza del modelo, no una medida absoluta de precisión. Para aplicaciones críticas, se recomienda validación humana adicional.

Última actualización de documentación: Enero 2026