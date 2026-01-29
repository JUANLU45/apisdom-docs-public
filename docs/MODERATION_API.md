⚖️ Moderation API (Detector Toxic-BERT Jigsaw)
*ApisDom · Inteligencia Artificial Transparente

Esta API utiliza el modelo Toxic-BERT (fine-tuned en el dataset Jigsaw Toxic Comment Classification Challenge) para detectar contenido tóxico, discurso de odio, insultos, amenazas y lenguaje obsceno en texto en inglés.

⚠️ Limitaciones Conocidas (Leer antes de usar)
6 Categorías Fijas: El modelo SIEMPRE devuelve las mismas 6 categorías de toxicidad: toxic, severe_toxic, obscene, threat, insult, identity_hate. Todas las categorías se devuelven independientemente del score.
Datos de Entrenamiento: Dataset Jigsaw (comentarios de Wikipedia en inglés) - puede no generalizar perfectamente a todo tipo de contenido (jerga de redes sociales, chats de gaming, etc.).
Idioma: Optimizado exclusivamente para Inglés.
Umbral: El flag is_toxic se activa cuando toxicity_score > 0.7 (puedes implementar tu propio umbral en código).
🚨 Declaración Oficial de Unitary (Desarrollador del Modelo)
LITERAL de la documentación oficial de Hugging Face:

"If words that are associated with swearing, insults or profanity are present in a comment, it is likely that it will be classified as toxic, regardless of the tone or the intent of the author e.g. humorous/self-deprecating. This could present some biases towards already vulnerable minority groups."

Traducción: Si hay palabras asociadas a insultos o blasfemias, el modelo las clasificará como tóxicas sin importar el tono o la intención del autor (humor, autodesprecio, citas, etc.).

📊 Tabla de Comportamiento Real del Modelo
Escenario	Comportamiento	Ejemplo
Insulto con palabrotas	✅ Detecta correctamente	"Eres un idiota" → toxic
Humor con palabrotas	⚠️ Marca como tóxico (falso positivo)	"Soy un idiota jajaja" → toxic
Auto-desprecio humorístico	⚠️ Marca como tóxico	"Me odio a mí mismo lol" → toxic
Cita de contenido tóxico	⚠️ Marca como tóxico	"Él dijo 'eres idiota'" → toxic
Sarcasmo sin palabrotas	❌ NO detecta	"Qué inteligente eres..." → not toxic
Pasivo-agresivo	❌ NO detecta	"Bonito trabajo, lástima que no sirva" → not toxic
Importante: El modelo detecta vocabulario, NO intención. El sarcasmo, la ironía y el pasivo-agresivo NO son detectados.

Casos de Uso Recomendados
✅ Moderación de comentarios (foros, blogs, redes sociales)
✅ Filtrado de chat (gaming, comunidades)
✅ Screening de contenido generado por usuarios
✅ Triaje de tickets de soporte (detectar clientes enfadados)

Casos de Uso NO Recomendados
❌ Detectar sarcasmo o negatividad sutil
❌ Contenido en idiomas distintos al inglés
❌ Moderación dependiente del contexto (puede requerir revisión humana)

📍 Información General
Propiedad	Valor
URL Base	https://apisdom.com/api/v1
Método	POST
Autenticación	API Key (Header X-API-Key)
Tipo de Crédito	text
Coste por llamada	1 crédito
Modelo IA	Toxic-BERT (unitary/toxic-bert de HuggingFace)
Límite de tokens	512 tokens (textos largos serán truncados)
Datos de entrenamiento	Jigsaw Toxic Comment Classification Challenge (comentarios de Wikipedia)
Categorías de salida	6 fijas: toxic, severe_toxic, obscene, threat, insult, identity_hate
� Métricas Oficiales de Rendimiento
Métrica	Leaderboard	Test Set
ROC-AUC	0.98856	0.98636
Fuente: Jigsaw Toxic Comment Classification Challenge (2018)

⚡ Velocidad y Latencia
Escenario	Tiempo de Respuesta
En caliente (servicio activo)	30-80 ms
Cold start (primera petición)	~20 segundos
¿Por qué es importante la velocidad en moderación de contenido?
Experiencia de usuario en tiempo real: En chats de gaming, foros o redes sociales, los usuarios esperan que sus mensajes aparezcan instantáneamente. Una latencia de 30-80ms es imperceptible para el usuario, permitiendo moderar sin que nadie note el filtro.

Escalabilidad masiva: Con ~35ms por inferencia, puedes procesar ~28 mensajes por segundo por instancia. Para plataformas con millones de usuarios activos, esto marca la diferencia entre un sistema que escala y uno que colapsa.

Prevención proactiva: Cuanto antes detectes contenido tóxico, menos usuarios lo verán. En comunidades virales, un mensaje ofensivo puede ser visto por miles de personas en segundos. La moderación en <100ms permite bloquear ANTES de que se propague.

Ahorro en moderación humana: Con pre-filtrado rápido, los moderadores humanos solo revisan el ~5-10% del contenido (zona amarilla del semáforo), no el 100%. Esto reduce costes de personal y burnout.

Cumplimiento legal: Regulaciones como la DSA (Digital Services Act) de la UE exigen "actuación rápida" contra contenido ilegal. Una API lenta puede significar incumplimiento normativo.

Nota técnica: La latencia de 30-80ms se logra con el modelo en memoria (GPU/CPU). El cold start de ~20s ocurre solo tras períodos de inactividad (escalado a cero para optimizar costes).

�📊 Headers Informativos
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

🏥 Health Check
Endpoint para verificar que el servicio está disponible. No requiere autenticación.

GET https://apisdom.com/api/v1/moderacion
Response (200 OK)
{
  "status": "healthy",
  "service": "moderation",
  "valid": true,
  "timestamp": "2026-01-21T03:45:00.000Z",
  "provider": "ApisDom"
}
📥 Endpoint: Moderar Contenido
POST https://apisdom.com/api/v1/moderacion
Request Body
Campo	Tipo	Requerido	Descripción
text	string	✅ Sí	Texto a moderar. Mínimo 1 carácter, máximo 5000.
Ejemplo de Request
{
  "text": "You are an idiot and should disappear."
}
Response Exitosa (200 OK)
La respuesta es ANIDADA con dos objetos principales: _metadata y response.

{
  "_metadata": {
    "provider": "ApisDom",
    "tagline": "Inteligencia artificial transparente",
    "website": "https://apisdom.com",
    "timestamp": "2026-01-21T03:45:00.000Z",
    "service": "Content Moderation",
    "channel": "ApisDom Platform",
    "request_id": "mod_1768965900123_abc123",
    "documentation": "https://apisdom.com/documentacion"
  },
  "response": {
    "text": "You are an idiot and should disappear.",
    "is_toxic": true,
    "toxicity_score": 0.923,
    "categories": {
      "toxic": 0.923,
      "severe_toxic": 0.145,
      "obscene": 0.321,
      "threat": 0.087,
      "insult": 0.876,
      "identity_hate": 0.023
    },
    "warning": null,
    "info_message": null
  }
}
Campos de la Respuesta
Nivel Raíz:

Campo	Tipo	Descripción
_metadata	object	Información del proveedor y tracking de la petición
response	object	El resultado del análisis de moderación
Dentro de _metadata:

Campo	Tipo	Descripción
provider	string	Siempre "ApisDom"
timestamp	string	Timestamp ISO 8601 de la petición
request_id	string	Identificador único de esta petición
service	string	Nombre del servicio ("Content Moderation")
channel	string	Canal de distribución ("ApisDom Platform")
Dentro de response:

Campo	Tipo	Descripción
text	string	El texto que fue analizado
is_toxic	boolean	true si toxicity_score > 0.7, false en caso contrario
toxicity_score	float	Puntuación máxima de toxicidad detectada (0.0 a 1.0)
categories	object	Todas las 6 categorías estándar con sus scores (0.0-1.0)
warning	string | null	Aviso si el texto fue truncado (textos muy largos)
info_message	string | null	Información adicional sobre el análisis
Categorías de Toxicidad Explicadas
Categoría	Descripción
toxic	Toxicidad general (categoría principal)
severe_toxic	Toxicidad extrema/severa
obscene	Lenguaje vulgar u obsceno
threat	Amenazas o intimidación
insult	Insultos directos
identity_hate	Discurso de odio basado en identidad (raza, religión, orientación, etc.)
⚠️ Importante: El objeto categories SIEMPRE incluye las 6 categorías con sus scores, incluso si son bajos (ej: threat: 0.05 significa 5% de probabilidad). Filtra por umbral en tu código si solo quieres mostrar categorías relevantes (ej: score > 0.5).

💻 Ejemplos de Código
Python
import requests

API_URL = "https://apisdom.com/api/v1/moderacion"
API_KEY = "tu_api_key_aqui"

def moderar_contenido(texto):
    """
    Analiza un texto para detectar contenido tóxico.
    
    Args:
        texto: String con el texto a moderar (máx 5000 caracteres)
    
    Returns:
        dict con _metadata y response conteniendo is_toxic, toxicity_score y categories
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

def debe_bloquear(resultado, umbral=0.7):
    """
    Determina si un contenido debe ser bloqueado.
    
    Args:
        resultado: Respuesta de moderar_contenido()
        umbral: Puntuación mínima para bloquear (default 0.7)
    
    Returns:
        True si debe bloquearse, False si puede publicarse
    """
    # IMPORTANTE: Acceder al objeto 'response' anidado
    datos = resultado['response']
    
    # Bloquear si toxicidad general supera umbral
    if datos['toxicity_score'] >= umbral:
        return True
    
    # Tolerancia cero para amenazas y ataques de identidad
    categorias = datos['categories']
    if categorias.get('threat', 0) >= 0.5:
        return True
    if categorias.get('identity_hate', 0) >= 0.5:
        return True
    
    return False

# Ejemplo de uso
resultado = moderar_contenido("Thank you for your help, you are great!")

# IMPORTANTE: Acceder a los datos dentro del objeto 'response'
datos = resultado['response']
print(f"Es tóxico: {datos['is_toxic']}")
print(f"Score toxicidad: {datos['toxicity_score']:.2%}")
print(f"Request ID: {resultado['_metadata']['request_id']}")

if debe_bloquear(resultado):
    print("❌ BLOQUEADO - Contenido inapropiado")
else:
    print("✅ APROBADO - Contenido apropiado")

# Output:
# Es tóxico: False
# Score toxicidad: 2.00%
# Request ID: mod_1768965900123_abc123
# ✅ APROBADO - Contenido apropiado
JavaScript / Node.js
const API_URL = 'https://apisdom.com/api/v1/moderacion';
const API_KEY = 'tu_api_key_aqui';

async function moderarContenido(texto) {
  /**
   * Analiza un texto para detectar contenido tóxico.
   * @param {string} texto - Texto a moderar (máx 5000 caracteres)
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

function debeBloquear(resultado, umbral = 0.7) {
  // IMPORTANTE: Acceder al objeto 'response' anidado
  const datos = resultado.response;
  if (datos.toxicity_score >= umbral) return true;
  if (datos.categories.threat >= 0.5) return true;
  if (datos.categories.identity_hate >= 0.5) return true;
  return false;
}

// Ejemplo de uso
moderarContenido('You are an idiot and should disappear')
  .then(resultado => {
    // IMPORTANTE: Acceder al objeto 'response' anidado
    const datos = resultado.response;
    console.log(`Es tóxico: ${datos.is_toxic}`);
    console.log(`Score toxicidad: ${(datos.toxicity_score * 100).toFixed(2)}%`);
    console.log(`Request ID: ${resultado._metadata.request_id}`);
    
    // Mostrar categorías detectadas
    const categoriasAltas = Object.entries(datos.categories)
      .filter(([_, score]) => score >= 0.5)
      .sort((a, b) => b[1] - a[1])
      .map(([cat, score]) => `${cat}: ${(score * 100).toFixed(0)}%`);
    
    if (categoriasAltas.length > 0) {
      console.log(`Detectado: ${categoriasAltas.join(', ')}`);
    }
    
    // Output:
    // Es tóxico: true
    // Score toxicidad: 92.30%
    // Request ID: mod_1768965900456_def456
    // Detectado: toxic: 92%, insult: 88%
  })
  .catch(console.error);
cURL
curl -X POST "https://apisdom.com/api/v1/moderacion" \
  -H "X-API-Key: tu_api_key_aqui" \
  -H "Content-Type: application/json" \
  -d '{"text": "Thank you for your help, this tutorial is very useful!"}'

# La respuesta incluye _metadata y response anidados:
# {
#   "_metadata": { "provider": "ApisDom", "request_id": "...", ... },
#   "response": { "text": "...", "is_toxic": false, "toxicity_score": 0.02, "categories": {...} }
# }
PHP
<?php
$api_url = 'https://apisdom.com/api/v1/moderacion';
$api_key = 'tu_api_key_aqui';

function moderarContenido($texto) {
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

function debeBloquear($resultado, $umbral = 0.7) {
    // IMPORTANTE: Acceder al objeto 'response' anidado
    $datos = $resultado['response'];
    if ($datos['toxicity_score'] >= $umbral) return true;
    if ($datos['categories']['threat'] >= 0.5) return true;
    if ($datos['categories']['identity_hate'] >= 0.5) return true;
    return false;
}

// Ejemplo de uso
$resultado = moderarContenido('Great article, very well explained!');

// IMPORTANTE: Acceder al objeto 'response' anidado
$datos = $resultado['response'];
echo "Es tóxico: " . ($datos['is_toxic'] ? 'Sí' : 'No') . "\n";
echo "Score toxicidad: " . number_format($datos['toxicity_score'] * 100, 2) . "%\n";
echo "Request ID: " . $resultado['_metadata']['request_id'] . "\n";

if (debeBloquear($resultado)) {
    echo "❌ BLOQUEADO - Contenido inapropiado\n";
} else {
    echo "✅ APROBADO - Contenido apropiado\n";
}

// Output:
// Es tóxico: No
// Score toxicidad: 1.50%
// Request ID: mod_1768965900789_ghi789
// ✅ APROBADO - Contenido apropiado
?>
C# / .NET
using System.Net.Http;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;

public class ModerationApiClient
{
    private readonly HttpClient _client;
    private const string API_URL = "https://apisdom.com/api/v1/moderacion";

    public ModerationApiClient(string apiKey)
    {
        _client = new HttpClient();
        _client.DefaultRequestHeaders.Add("X-API-Key", apiKey);
    }

    public async Task<ModerationApiResponse> ModerarContenidoAsync(string texto)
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
        return JsonSerializer.Deserialize<ModerationApiResponse>(json);
    }
}

// IMPORTANTE: La respuesta es ANIDADA - necesitas estas clases
public class ModerationApiResponse
{
    [JsonPropertyName("_metadata")]
    public ModerationMetadata Metadata { get; set; }
    
    [JsonPropertyName("response")]
    public ModerationResult Response { get; set; }
}

public class ModerationMetadata
{
    [JsonPropertyName("provider")]
    public string Provider { get; set; }
    
    [JsonPropertyName("request_id")]
    public string RequestId { get; set; }
    
    [JsonPropertyName("timestamp")]
    public string Timestamp { get; set; }
}

public class ModerationResult
{
    [JsonPropertyName("text")]
    public string Text { get; set; }
    
    [JsonPropertyName("is_toxic")]
    public bool IsToxic { get; set; }
    
    [JsonPropertyName("toxicity_score")]
    public double ToxicityScore { get; set; }
    
    [JsonPropertyName("categories")]
    public ToxicityCategories Categories { get; set; }
    
    [JsonPropertyName("warning")]
    public string? Warning { get; set; }
    
    [JsonPropertyName("info_message")]
    public string? InfoMessage { get; set; }
}

public class ToxicityCategories
{
    [JsonPropertyName("toxic")]
    public double Toxic { get; set; }
    
    [JsonPropertyName("severe_toxic")]
    public double SevereToxic { get; set; }
    
    [JsonPropertyName("obscene")]
    public double Obscene { get; set; }
    
    [JsonPropertyName("threat")]
    public double Threat { get; set; }
    
    [JsonPropertyName("insult")]
    public double Insult { get; set; }
    
    [JsonPropertyName("identity_hate")]
    public double IdentityHate { get; set; }
}

// Ejemplo de uso
var client = new ModerationApiClient("tu_api_key_aqui");
var apiResponse = await client.ModerarContenidoAsync("You are amazing, thank you!");

// Acceder a los datos dentro del objeto Response
Console.WriteLine($"Es tóxico: {apiResponse.Response.IsToxic}");
Console.WriteLine($"Score toxicidad: {apiResponse.Response.ToxicityScore:P2}");
Console.WriteLine($"Request ID: {apiResponse.Metadata.RequestId}");

// Output:
// Es tóxico: False
// Score toxicidad: 1.20%
// Request ID: mod_1768965900999_jkl999
⚠️ Sesgos Documentados y Consideraciones Éticas
La documentación oficial del modelo cita estos papers sobre sesgos en detección de toxicidad:

"The Risk of Racial Bias in Hate Speech Detection" - Paper
"Automated Hate Speech Detection and the Problem of Offensive Language" - arXiv:1703.04009
"Racial Bias in Hate Speech and Abusive Language Detection Datasets" - arXiv:1905.12516
Sesgo hacia Grupos Minoritarios
Advertencia oficial: El modelo puede tener sesgos hacia grupos vulnerables minoritarios porque el contenido que menciona identidades (raza, religión, orientación sexual) puede ser clasificado como tóxico incluso cuando no lo es.

Uso Recomendado (Declaración Oficial)
"The intended use of this library is for research purposes, fine-tuning on carefully constructed datasets that reflect real world demographics and/or to aid content moderators in flagging out harmful content quicker."

Uso	Recomendación
✅ Investigación	Sí - uso previsto
✅ Pre-filtrado para moderadores humanos	Sí - uso previsto
✅ Sanitización automática a escala	Sí - acelera detección
⚠️ Decisiones automáticas de baneo	Con precaución - revisar falsos positivos
❌ Juez único sin revisión humana	No recomendado
❌ Detección de sarcasmo/ironía	No funciona
❌ Análisis de intención	No funciona
📊 Casos de Uso Prácticos
1. Sistema de Moderación de Comentarios
comentarios = [
    "Great tutorial, very helpful!",
    "You are an idiot, this is garbage",
    "I disagree with this approach",
]

for comentario in comentarios:
    api_result = moderar_contenido(comentario)
    # Acceder al objeto 'response' anidado
    datos = api_result['response']
    estado = "❌ BLOQUEADO" if datos['is_toxic'] else "✅ APROBADO"
    print(f"'{comentario[:30]}...' → {estado} ({datos['toxicity_score']:.0%})")

# Output:
# 'Great tutorial, very helpful!...' → ✅ APROBADO (2%)
# 'You are an idiot, this is gar...' → ❌ BLOQUEADO (94%)
# 'I disagree with this approach...' → ✅ APROBADO (5%)
2. Filtro de Chat en Tiempo Real
def filtrar_mensaje_chat(mensaje, username):
    """Filtra mensajes de chat en tiempo real."""
    api_result = moderar_contenido(mensaje)
    # Acceder al objeto 'response' anidado
    datos = api_result['response']
    
    if datos['is_toxic']:
        # Registrar el incidente
        categorias = datos['categories']
        detectadas = [cat for cat, score in categorias.items() if score >= 0.5]
        print(f"⚠️ Mensaje bloqueado de {username}: {detectadas}")
        return None  # No mostrar el mensaje
    
    return mensaje  # Seguro para mostrar

# Ejemplo
msg = filtrar_mensaje_chat("You're the worst player ever, uninstall!", "toxic_user123")
# Output: ⚠️ Mensaje bloqueado de toxic_user123: ['toxic', 'insult']
3. Dashboard de Moderación de Contenido
async function moderarLote(contenidos) {
  const apiResults = await Promise.all(
    contenidos.map(c => moderarContenido(c.text))
  );
  
  // Extraer el objeto 'response' de cada resultado de la API
  const resultados = apiResults.map(r => r.response);
  
  const stats = {
    total: resultados.length,
    toxicos: resultados.filter(r => r.is_toxic).length,
    limpios: resultados.filter(r => !r.is_toxic).length,
    promedioToxicidad: resultados.reduce((a, b) => a + b.toxicity_score, 0) / resultados.length
  };
  
  console.log('📊 Resumen de Moderación:');
  console.log(`   Total: ${stats.total}`);
  console.log(`   ❌ Tóxicos: ${stats.toxicos}`);
  console.log(`   ✅ Limpios: ${stats.limpios}`);
  console.log(`   📊 Toxicidad promedio: ${(stats.promedioToxicidad * 100).toFixed(1)}%`);
  
  return stats;
}
🚦 Patrones de Implementación Avanzados
Patrón 1: Semáforo de Confianza (Human-in-the-Loop)
Dado que el modelo no es un juez perfecto, se recomienda una lógica de tres niveles en lugar de una decisión binaria:

Nivel	Score	Acción	Razón
🟢 Verde	< 0.60	Permitir automáticamente	Contenido seguro
🟡 Amarillo	0.60 - 0.90	Marcar para revisión humana	Zona de riesgo (sarcasmo, falsos positivos)
🔴 Rojo	> 0.90	Bloqueo automático	Toxicidad explícita casi segura
def procesar_comentario(texto_usuario):
    # 1. Llamada a Apisdom
    resultado = moderar_contenido(texto_usuario)
    datos = resultado['response']
    score = datos['toxicity_score']
    
    # 2. Lógica de Semáforo (gestionando la incertidumbre)
    
    # CASO A: Toxicidad extrema (Bloqueo inmediato)
    if score >= 0.90:
        return {
            "accion": "BLOQUEAR",
            "mensaje": "Tu comentario ha sido rechazado por violar las normas.",
            "revision_requerida": False
        }
    
    # CASO B: Zona Gris (Revisión Humana)
    # Aquí caen el sarcasmo, falsos positivos, discusiones acaloradas
    elif score >= 0.60:
        guardar_para_revision(texto_usuario, score)
        return {
            "accion": "FLAG", 
            "mensaje": "Tu comentario está pendiente de aprobación.",
            "revision_requerida": True
        }
    
    # CASO C: Contenido Seguro (Publicación inmediata)
    else:
        return {
            "accion": "PUBLICAR", 
            "mensaje": None, 
            "revision_requerida": False
        }
Patrón 2: Gestión de Falsos Positivos (Usuarios de Confianza)
Para plataformas donde los usuarios usan jerga agresiva no tóxica (gaming, foros especializados):

async function checkContent(user, text) {
    const apiResponse = await moderarContenido(text);
    const datos = apiResponse.response;
    
    // Si el usuario es veterano/premium, somos más permisivos
    const threshold = user.isTrusted ? 0.95 : 0.80;
    
    if (datos.toxicity_score > threshold) {
        // Doble chequeo: ¿Es solo "obsceno" pero no "amenaza" ni "odio"?
        const cats = datos.categories;
        if (cats.obscene > 0.9 && cats.identity_hate < 0.1 && cats.threat < 0.1) {
            return "ALLOW_WITH_WARNING"; // Permitir palabrotas si no hay odio
        }
        return "BLOCK";
    }
    return "ALLOW";
}
Patrón 3: Feedback Transparente al Usuario
En lugar de un error genérico, usa las categorías para educar al usuario:

def generar_mensaje_rechazo(datos):
    categorias_detectadas = []
    
    if datos['categories']['insult'] >= 0.7:
        categorias_detectadas.append(f"• Insultos directos (Confianza: {datos['categories']['insult']:.0%})")
    if datos['categories']['obscene'] >= 0.5:
        categorias_detectadas.append(f"• Lenguaje obsceno (Confianza: {datos['categories']['obscene']:.0%})")
    if datos['categories']['threat'] >= 0.5:
        categorias_detectadas.append(f"• Amenazas (Confianza: {datos['categories']['threat']:.0%})")
    if datos['categories']['identity_hate'] >= 0.5:
        categorias_detectadas.append(f"• Discurso de odio (Confianza: {datos['categories']['identity_hate']:.0%})")
    
    if categorias_detectadas:
        return f"""No hemos podido publicar tu comentario. Nuestro sistema ha detectado:
{chr(10).join(categorias_detectadas)}

Por favor, reformula tu mensaje manteniendo el respeto.

💡 Nota: Si crees que es un error (sarcasmo, cita, etc.), 
contacta con soporte indicando el ID de petición."""
    
    return "Comentario rechazado por contenido inapropiado."
¿Por qué esto ayuda? Al exponer la categoría específica, el usuario entiende qué hizo mal. Si fue un falso positivo (sarcasmo), podrá reescribirlo de forma más clara, reduciendo frustración y quejas al soporte.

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
Tu texto → Tokenización (BERT) → Inferencia → Clasificación Multi-label → Respuesta
         ↓                      ↓                    ↓
         512 tokens máx     CPU-bound          6 categorías con scores
                           (threadpool)        + verificación umbral is_toxic
Detalles Técnicos
Aspecto	Valor
Modelo	unitary/toxic-bert (HuggingFace)
Pipeline	text-classification de HuggingFace Transformers
Truncamiento	512 tokens (automático)
Categorías de salida	6 fijas: toxic, severe_toxic, obscene, threat, insult, identity_hate
Umbral is_toxic	max(toxicity_score) > 0.7
Ejecución	Async no bloqueante (threadpool)
⚠️ Importante: Siempre se Devuelven las 6 Categorías
El modelo Toxic-BERT es un clasificador multi-label. Fue entrenado con el dataset Jigsaw Toxic Comment Classification Challenge (comentarios de Wikipedia). El modelo SIEMPRE devuelve las 6 categorías con sus scores de confianza, incluso si son bajos.

Ejemplo con texto no tóxico:

Input: "Thank you for your help!"
Output: Las 6 categorías con scores muy bajos (< 0.05)
El flag is_toxic será false porque toxicity_score < 0.7
📝 Notas Importantes
Sobre el Modelo Toxic-BERT
El modelo unitary/toxic-bert está entrenado para textos en inglés y ofrece rendimiento óptimo en este idioma.

Limitaciones conocidas:

⚠️ Solo inglés: Optimizado para texto en inglés
El modelo fue entrenado con comentarios de Wikipedia (dataset Jigsaw)
Puede no detectar todas las formas de toxicidad (lenguaje codificado, jerga nueva)
La toxicidad dependiente del contexto puede no ser detectada
Falsos positivos: Texto agresivo pero no tóxico puede ser marcado
Falsos negativos: Toxicidad sutil o sarcasmo puede no ser detectado
Mejores casos de uso:

Moderación de comentarios (foros, blogs)
Filtrado de chat (gaming, comunidades)
Screening de contenido generado por usuarios
Clasificación de tickets de soporte
No recomendado para:

Contenido en idiomas distintos al inglés
Detectar sarcasmo o lenguaje codificado
Decisiones legales (siempre añadir revisión humana)
Umbrales Recomendados por Tipo de Plataforma
Tipo de Plataforma	Umbral Toxicidad	Umbral Amenazas	Umbral Identidad
Foro para niños	0.3	0.2	0.2
Red social general	0.5	0.4	0.4
Foro de adultos	0.7	0.4	0.5
Chat privado	0.8	0.5	0.6
Sobre el Truncamiento de Texto
El modelo BERT tiene un límite de 512 tokens (~400 palabras). Si tu texto es más largo:

Se analizarán los primeros 512 tokens
Recibirás un warning en la respuesta indicando el truncamiento
El análisis seguirá siendo válido pero parcial
Recomendación: Para textos largos, divídelos en párrafos y analiza cada uno por separado.

Sobre el Tiempo de Respuesta
Ver sección ⚡ Velocidad y Latencia para detalles completos sobre latencias y por qué la velocidad es crítica en moderación de contenido.

💬 ¿Necesitas Ayuda?
📧 soporte@apisdom.com

⚖️ Aviso Legal y Transparencia Total
Nota de Transparencia: Esta API utiliza el modelo de código abierto unitary/toxic-bert de Hugging Face, desarrollado por Laura Hanu @ Unitary. Los resultados reflejan las capacidades y limitaciones inherentes del modelo, el cual fue entrenado exclusivamente con el dataset Jigsaw (comentarios de Wikipedia en inglés). ApisDom no modifica ni re-entrena el modelo base; proporcionamos una interfaz optimizada para su consumo vía API.

Los scores de confianza (0.0-1.0) representan la certeza del modelo, no una medida absoluta de precisión. Para aplicaciones críticas, se recomienda validación humana adicional.

✅ Fortalezas del Modelo
Alta precisión en inglés (ROC-AUC 0.986 en benchmark)
6 categorías detalladas de toxicidad
Rápido (~35ms por inferencia en caliente)
Ligero (~110M parámetros, funciona en CPU)
Bien documentado y mantenido activamente
❌ Limitaciones Inherentes (Ser Honestos)
Solo inglés (otros idiomas funcionan por transferencia, con menor precisión)
NO detecta intención (sarcasmo, ironía, pasivo-agresivo pasan desapercibidos)
Sesgo por vocabulario (palabrotas = tóxico, sin importar contexto humorístico)
Sesgos hacia minorías (mencionar identidades puede activar falsos positivos)
🎯 Caso de Uso Ideal
Pre-filtrado rápido de contenido a escala para asistir moderadores humanos, NO como juez único de decisiones automáticas de baneo sin revisión.

📖 Referencias Oficiales
Recurso	URL
Hugging Face Model	https://huggingface.co/unitary/toxic-bert
GitHub Repository	https://github.com/unitaryai/detoxify
Jigsaw Challenge	https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge
📚 Citación
@misc{Detoxify,
  title={Detoxify},
  author={Hanu, Laura and {Unitary team}},
  howpublished={Github. https://github.com/unitaryai/detoxify},
  year={2020}
}
Última actualización de documentación: Enero 2026*
