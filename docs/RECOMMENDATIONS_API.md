🧲 Recommendations API (Semantic Search all-MiniLM-L6-v2)
ApisDom · Inteligencia Artificial Transparente

Genera recomendaciones personalizadas basadas en similitud semántica utilizando sentence-transformers (all-MiniLM-L6-v2), identificando los contenidos más relevantes para una consulta específica.

⚠️ Limitaciones Conocidas (Leer antes de usar)
Modelo de Embeddings: Basado en sentence-transformers/all-MiniLM-L6-v2, optimizado para similitud semántica en inglés. Funciona con español pero con menor precisión.
Límite de Tokens: Cada texto (query y contents) se trunca a 512 tokens máximo (aproximadamente 380 palabras). Textos más largos serán recortados automáticamente.
Ranking por Similitud: Los resultados se ordenan por score de cosine similarity (0.0-1.0). Un score de 0.85+ indica alta relevancia semántica.
Cantidad de Contenidos: Máximo 100 items por petición. Para datasets grandes, implementa paginación en tu código.
Idioma: Optimizado para inglés. Funciona en español, francés, alemán, italiano y otros idiomas latinos pero con menor precisión.
Casos de Uso Recomendados
✅ Motores de búsqueda semántica (e-commerce, documentación)
✅ Sistemas de recomendación de contenido (artículos, productos, videos)
✅ Autocompletado inteligente basado en contexto
✅ Clasificación y clustering de documentos similares
✅ Búsqueda de duplicados o contenido relacionado
Casos de Uso NO Recomendados
❌ Búsqueda exacta de palabras clave (usa búsqueda tradicional)
❌ Comparación de código fuente (requiere modelos especializados)
❌ Textos con jerga técnica muy específica (puede no generalizarse bien)
🎯 Optimización de Relevancia (Semantic Enrichment)
⚠️ REQUISITO DE INTEGRACIÓN: Esta sección es obligatoria para obtener resultados precisos en búsquedas complejas. El 90% de los problemas de "baja precisión" se resuelven aplicando estas técnicas.

El Concepto Clave
El motor de recomendaciones funciona mediante similitud vectorial. Esto significa que calcula la distancia matemática entre el texto de la consulta (query) y el texto de los elementos (contents).

Limitación crítica: El motor NO realiza inferencias lógicas ni tiene conocimiento externo.

Lo que el modelo PUEDE hacer	Lo que el modelo NO puede hacer
Comparar palabras y sus sinónimos aprendidos	"Saber" que Tesla es ecológico
Detectar similitud semántica entre frases	Inferir atributos no escritos
Ordenar por relevancia textual	Razonar sobre el mundo real
Ejemplo real:

❌ El motor NO "sabe" que un Tesla es "ecológico"
✅ El motor SÍ sabe que "Tesla" y "electric car eco-friendly" son similares SI tú escribes ambos
Cómo Estructurar el Payload (contents)
No envíes solo el nombre del producto. Concatena las características clave, categorías y sinónimos dentro de la misma cadena de texto.

❌ Forma Incorrecta (Baja Precisión)
El modelo solo tiene el nombre para trabajar. Resultados pobres garantizados.

{
  "query": "laptop económica para estudiante",
  "contents": [
    "HP 15",
    "MacBook Pro",
    "Dell Inspiron"
  ]
}
Resultado: Scores bajos (~0.30-0.45), el modelo no tiene contexto para decidir.

✅ Forma Recomendada (Alta Precisión - Score > 0.70)
El modelo recibe contexto semántico explícito.

{
  "query": "laptop económica para estudiante",
  "contents": [
    "HP 15 [económico, estudiante, ofimática, barato, gama entrada, precio bajo]",
    "MacBook Pro [profesional, diseño gráfico, potente, alto rendimiento, caro, premium]",
    "Dell Inspiron [gama media, versátil, oficina, estudiante, buen precio]"
  ]
}
Resultado: HP 15 obtiene score ~0.75+, MacBook Pro queda abajo (~0.35) porque "caro" es opuesto a "económica".

Ejemplo Comparativo Real (Probado)
Búsqueda: "electric car sustainable eco-friendly environment"

Tipo de Dato Enviado	Item	Score	Explicación
❌ Solo nombre: "BMW iX"	BMW iX	0.65	El modelo asocia vagamente "BMW" con "car"
✅ Enriquecido: "Tesla Model 3 electric car sustainable eco-friendly zero emissions"	Tesla Model 3	0.73	Match semántico fuerte con todos los términos
Diferencia: +12% de precisión solo por añadir descriptores semánticos.

Fórmula de Enriquecimiento Recomendada
Procesa tus datos ANTES de enviarlos a la API siguiendo este patrón:

{Nombre del Producto} + {Categoría} + {Atributos/Adjetivos} + {Sinónimos}
Ejemplos por industria:

Industria	Solo Nombre (❌)	Enriquecido (✅)
E-commerce	"iPhone 15 Pro"	"iPhone 15 Pro smartphone premium caro Apple fotografía profesional alta gama flagship"
Recetas	"Hamburguesa"	"Hamburguesa carne roja grasa comida rápida alto calórico indulgente no saludable"
Artículos	"Guía Docker"	"Guía Docker contenedores DevOps despliegue infraestructura microservicios tutorial técnico"
Tickets	"Error login"	"Error login acceso cuenta contraseña autenticación problema técnico usuario bloqueado"
Caso Especial: Atributos Negativos
Para búsquedas con criterios de exclusión (ej: "saludable", "barato"), incluye explícitamente los atributos negativos en los items que NO deberían matchear:

{
  "query": "desayuno saludable energía natural",
  "contents": [
    "Avocado toast proteína huevo omega3 saludable nutritivo energía natural",
    "Hamburguesa queso bacon [GRASA, comida rápida, POCO SALUDABLE, calórico]",
    "Smoothie frutas avena antioxidantes energía natural fibra saludable"
  ]
}
Resultado: La hamburguesa queda al final porque "poco saludable" aumenta la distancia vectorial con "saludable".

🌐 Idioma: Mejor Rendimiento en Inglés
El modelo all-MiniLM-L6-v2 fue entrenado principalmente en inglés. Funciona en español, pero:

Idioma	Precisión Relativa	Recomendación
Inglés	100% (baseline)	✅ Usar siempre que sea posible
Español	~85-90%	⚠️ Funciona, pero scores ligeramente menores
Francés/Alemán	~80-85%	⚠️ Similar a español
Otros	Variable	❌ No recomendado para producción
Consejo: Si tu aplicación es multilingüe, considera traducir queries y contents a inglés antes de enviarlos, o usa descriptores bilingües:

{
  "contents": [
    "Tesla Model 3 electric car coche eléctrico sustainable sostenible eco-friendly ecológico"
  ]
}
Implementación Práctica: Pre-procesador de Contenidos
def enriquecer_producto(nombre, categoria, atributos, sinonimos=None):
    """
    Prepara un item para máxima precisión en la API de Recomendaciones.
    
    Args:
        nombre: Nombre del producto ("Tesla Model 3")
        categoria: Categoría principal ("electric car")
        atributos: Lista de características ["sustainable", "eco-friendly", "zero emissions"]
        sinonimos: Términos alternativos opcionales ["green", "clean energy"]
    
    Returns:
        String optimizado para la API
    """
    partes = [nombre, categoria]
    partes.extend(atributos)
    if sinonimos:
        partes.extend(sinonimos)
    return " ".join(partes)

# Ejemplo de uso
productos_raw = [
    {"nombre": "Tesla Model 3", "categoria": "electric car", 
     "atributos": ["sustainable", "eco-friendly", "zero emissions", "long range"]},
    {"nombre": "BMW X5", "categoria": "SUV gasoline", 
     "atributos": ["powerful", "luxury", "premium", "high consumption"]},
]

# Convertir a formato optimizado para la API
contents_optimizados = [
    enriquecer_producto(**p) for p in productos_raw
]
# Resultado: ["Tesla Model 3 electric car sustainable eco-friendly zero emissions long range", ...]
Resumen: Checklist de Optimización
Antes de llamar a la API, verifica:

 ¿Mis contents incluyen más que solo el nombre?
 ¿He añadido categorías y atributos descriptivos?
 ¿He incluido sinónimos de términos clave?
 ¿He marcado atributos negativos explícitamente donde aplique?
 ¿Estoy usando inglés para máxima precisión? (opcional pero recomendado)
Conclusión: La "inteligencia" del motor depende de la calidad de tus datos. Datos ricos = resultados precisos. Datos pobres = resultados pobres. No es un fallo de la API, es un requisito de los modelos de embeddings.

📍 Información General
Propiedad	Valor
URL Base	https://apisdom.com/api/v1
Método	POST
Autenticación	API Key (Header X-API-Key)
Tipo de Crédito	recommendation
Coste por llamada	1 crédito
Modelo IA	sentence-transformers/all-MiniLM-L6-v2
Límite de tokens	512 tokens por texto (query y cada content)
Máximo de items	100 contenidos por petición
Rango de score	0.0 (sin relación) a 1.0 (idéntico)
📊 Headers Informativos
La API devuelve headers que te permiten controlar tu consumo:

Header	Descripción
X-RateLimit-Limit	Tu límite de peticiones por minuto
X-RateLimit-Remaining	Peticiones restantes en la ventana actual
Retry-After	Segundos a esperar si recibes 429
❄️ Cold Start
Para optimizar costes, los microservicios de IA escalan a cero cuando no hay actividad.

💡 Nota: La primera petición puede tardar más de lo normal (hasta 20 segundos) mientras el servicio arranca. Las peticiones siguientes serán mucho más rápidas mientras el servicio permanezca activo.

💳 Planes y Precios
Consulta los planes disponibles y precios actualizados en: apisdom.com/pricing

🔐 Autenticación
Todas las peticiones requieren tu API Key en el header X-API-Key:

X-API-Key: tu_api_key_aqui
Puedes obtener tu API Key desde el panel de usuario en apisdom.com/dashboard.

📥 Endpoint: Generar Recomendaciones
POST https://apisdom.com/api/v1/recommendations
Request Body
Campo	Tipo	Requerido	Default	Descripción
query	string	✅ Sí	-	Texto de búsqueda. Mínimo 3, máximo 500 caracteres.
contents	string[]	✅ Sí	-	Lista de contenidos a comparar. Mínimo 1, máximo 100 items. Cada item máximo 1000 caracteres.
top_k	int	❔ Opcional	5	Número de resultados a devolver. Mínimo 1, máximo 20.
Validaciones Importantes
query debe tener entre 3 y 500 caracteres
contents debe contener entre 1 y 100 items
Cada item en contents no puede exceder 1000 caracteres
top_k debe estar entre 1 y 20
Los resultados se ordenan por score descendente (mayor similitud primero)
Ejemplo de Request
{
  "query": "machine learning tutorials for beginners",
  "contents": [
    "Python ML basics: Linear regression and classification",
    "JavaScript introduction: Variables, functions and loops",
    "Deep Learning with PyTorch: Neural networks from scratch",
    "Data Science with pandas: Data manipulation and analysis",
    "React frontend development: Components and hooks",
    "Natural Language Processing: Text analysis with transformers",
    "SQL databases: Queries and optimization",
    "Docker containerization: Build and deploy applications"
  ],
  "top_k": 5
}
Response Exitosa (200 OK)

La respuesta es ANIDADA con dos objetos principales: _metadata y response.

{
  "_metadata": {
    "provider": "ApisDom",
    "tagline": "Inteligencia artificial transparente",
    "website": "https://apisdom.com",
    "timestamp": "2026-01-26T14:30:00.000Z",
    "service": "Recommendations",
    "channel": "ApisDom Platform",
    "request_id": "rec_1768954704623_xyz789",
    "documentation": "https://apisdom.com/documentacion"
  },
  "response": {
    "results": [
      {
        "item": "Python ML basics: Linear regression and classification",
        "score": 0.8947,
        "rank": 1
      },
      {
        "item": "Deep Learning with PyTorch: Neural networks from scratch",
        "score": 0.8523,
        "rank": 2
      },
      {
        "item": "Natural Language Processing: Text analysis with transformers",
        "score": 0.7891,
        "rank": 3
      },
      {
        "item": "Data Science with pandas: Data manipulation and analysis",
        "score": 0.7234,
        "rank": 4
      },
      {
        "item": "SQL databases: Queries and optimization",
        "score": 0.4512,
        "rank": 5
      }
    ],
    "warning": null,
    "info_message": null
  }
}
Campos de la Respuesta
Nivel Raíz:

Campo	Tipo	Descripción
_metadata	object	Información del proveedor y tracking de la petición
response	object	El resultado de las recomendaciones
Dentro de _metadata:

Campo	Tipo	Descripción
provider	string	Siempre "ApisDom"
timestamp	string	Timestamp ISO 8601 de la petición
request_id	string	Identificador único de esta petición
service	string	Nombre del servicio ("Recommendations")
channel	string	Canal de distribución ("ApisDom Platform")
Dentro de response:

Campo	Tipo	Descripción
results	array	Lista de recomendaciones ordenadas por relevancia (score descendente)
results[].item	string	El contenido recomendado (uno de los items de contents)
results[].score	float	Score de similitud semántica (0.0 a 1.0). Cuanto más cercano a 1, mayor similitud.
results[].rank	int	Posición en el ranking (1 = más relevante)
warning	string | null	Aviso si el query fue truncado (textos muy largos)
info_message	string | null	Información adicional sobre el análisis (ej: cold start para free tier)
Interpretando los Scores
Los scores representan similitud semántica mediante cosine similarity entre embeddings:

Score	Interpretación	Ejemplo
0.85 - 1.0	Alta similitud semántica	Textos casi idénticos o muy relacionados
0.70 - 0.85	Similitud moderada-alta	Mismo tema con enfoques diferentes
0.50 - 0.70	Similitud moderada	Temas relacionados pero distintos
0.30 - 0.50	Similitud baja	Pocas palabras clave en común
0.0 - 0.30	Sin relación clara	Temas completamente diferentes
💻 Ejemplos de Código
Python
import requests

API_URL = "https://apisdom.com/api/v1/recommendations"
API_KEY = "tu_api_key_aqui"

def obtener_recomendaciones(query, contents, top_k=5):
    """
    Genera recomendaciones basadas en similitud semántica.
    
    Args:
        query: Texto de búsqueda (3-500 caracteres)
        contents: Lista de contenidos a comparar (1-100 items, máx 1000 chars/item)
        top_k: Número de resultados (1-20, default: 5)
    
    Returns:
        dict con _metadata y response conteniendo results ordenados por score
    """
    response = requests.post(
        API_URL,
        headers={
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "query": query,
            "contents": contents,
            "top_k": top_k
        }
    )
    
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 402:
        raise Exception("Sin créditos. Consulta planes en apisdom.com/pricing")
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")

# Ejemplo de uso: Motor de búsqueda de productos
productos = [
    "Laptop gaming RGB 16GB RAM NVIDIA RTX 4060",
    "Mouse inalámbrico ergonómico recargable",
    "Teclado mecánico retroiluminado switches azules",
    "Monitor 4K 27 pulgadas HDR 144Hz",
    "Auriculares Bluetooth cancelación de ruido",
    "SSD 1TB NVMe Gen4 alta velocidad",
    "Webcam Full HD 1080p con micrófono",
    "Silla ergonómica para oficina ajustable"
]

resultado = obtener_recomendaciones(
    query="laptop para gaming con buena gráfica",
    contents=productos,
    top_k=3
)

# IMPORTANTE: Acceder a los datos dentro del objeto 'response'
datos = resultado['response']
print("🎯 Productos recomendados:\n")
for rec in datos['results']:
    print(f"{rec['rank']}. {rec['item']}")
    print(f"   Similitud: {rec['score']:.2%}\n")

# Output:
# 🎯 Productos recomendados:
# 
# 1. Laptop gaming RGB 16GB RAM NVIDIA RTX 4060
#    Similitud: 91.23%
# 
# 2. Monitor 4K 27 pulgadas HDR 144Hz
#    Similitud: 68.45%
# 
# 3. SSD 1TB NVMe Gen4 alta velocidad
#    Similitud: 52.18%
JavaScript / Node.js
const API_URL = 'https://apisdom.com/api/v1/recommendations';
const API_KEY = 'tu_api_key_aqui';

async function obtenerRecomendaciones(query, contents, topK = 5) {
  /**
   * Genera recomendaciones basadas en similitud semántica.
   * @param {string} query - Texto de búsqueda (3-500 caracteres)
   * @param {string[]} contents - Lista de contenidos (1-100 items)
   * @param {number} topK - Número de resultados (1-20, default: 5)
   * @returns {Promise<Object>} - Resultado con _metadata y response
   */
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'X-API-Key': API_KEY,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      query: query,
      contents: contents,
      top_k: topK
    })
  });

  if (response.status === 402) {
    throw new Error('Sin créditos. Consulta planes en apisdom.com/pricing');
  }

  if (!response.ok) {
    throw new Error(`Error: ${response.status}`);
  }

  return response.json();
}

// Ejemplo de uso: Búsqueda de artículos relacionados
const articulos = [
  'Introducción a React Hooks y Context API',
  'Python para Data Science: NumPy y pandas',
  'Arquitectura de microservicios con Docker',
  'Machine Learning: Regresión lineal explicada',
  'Vue.js 3 Composition API: Guía completa',
  'Diseño de APIs RESTful con buenas prácticas',
  'TensorFlow vs PyTorch: Comparativa 2026'
];

obtenerRecomendaciones('tutorial de react para frontend', articulos, 3)
  .then(resultado => {
    // IMPORTANTE: Acceder al objeto 'response' anidado
    const datos = resultado.response;
    console.log('📚 Artículos recomendados:\n');
    datos.results.forEach(rec => {
      console.log(`${rec.rank}. ${rec.item}`);
      console.log(`   Relevancia: ${(rec.score * 100).toFixed(2)}%\n`);
    });
    
    // Output:
    // 📚 Artículos recomendados:
    // 
    // 1. Introducción a React Hooks y Context API
    //    Relevancia: 88.45%
    // 
    // 2. Vue.js 3 Composition API: Guía completa
    //    Relevancia: 71.23%
    // 
    // 3. Diseño de APIs RESTful con buenas prácticas
    //    Relevancia: 54.67%
  })
  .catch(console.error);
cURL
curl -X POST "https://apisdom.com/api/v1/recommendations" \
  -H "X-API-Key: tu_api_key_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "python machine learning",
    "contents": [
      "Python ML tutorial with scikit-learn",
      "JavaScript basics for beginners",
      "Deep Learning with TensorFlow",
      "SQL database optimization"
    ],
    "top_k": 3
  }'

# La respuesta incluye _metadata y response anidados:
# {
#   "_metadata": { "provider": "ApisDom", "request_id": "...", ... },
#   "response": {
#     "results": [
#       {"item": "Python ML tutorial with scikit-learn", "score": 0.92, "rank": 1},
#       {"item": "Deep Learning with TensorFlow", "score": 0.78, "rank": 2},
#       {"item": "SQL database optimization", "score": 0.35, "rank": 3}
#     ],
#     "warning": null,
#     "info_message": null
#   }
# }
PHP
<?php
$api_url = 'https://apisdom.com/api/v1/recommendations';
$api_key = 'tu_api_key_aqui';

function obtenerRecomendaciones($query, $contents, $top_k = 5) {
    global $api_url, $api_key;
    
    $ch = curl_init($api_url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_POST => true,
        CURLOPT_HTTPHEADER => [
            'X-API-Key: ' . $api_key,
            'Content-Type: application/json'
        ],
        CURLOPT_POSTFIELDS => json_encode([
            'query' => $query,
            'contents' => $contents,
            'top_k' => $top_k
        ])
    ]);
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    
    if ($httpCode === 402) {
        throw new Exception('Sin créditos. Consulta planes en apisdom.com/pricing');
    }
    
    return json_decode($response, true);
}

// Ejemplo de uso: Búsqueda de documentos
$documentos = [
    'Manual de usuario: Configuración inicial del sistema',
    'Guía de solución de problemas comunes',
    'Tutorial: Integración con APIs externas',
    'Referencia técnica: Comandos de consola',
    'FAQ: Preguntas frecuentes sobre facturación'
];

$resultado = obtenerRecomendaciones(
    'cómo configurar el sistema por primera vez',
    $documentos,
    3
);

// IMPORTANTE: Acceder al objeto 'response' anidado
$datos = $resultado['response'];
echo "📖 Documentos relevantes:\n\n";
foreach ($datos['results'] as $rec) {
    echo $rec['rank'] . ". " . $rec['item'] . "\n";
    echo "   Score: " . number_format($rec['score'] * 100, 2) . "%\n\n";
}

// Output:
// 📖 Documentos relevantes:
// 
// 1. Manual de usuario: Configuración inicial del sistema
//    Score: 89.34%
// 
// 2. Guía de solución de problemas comunes
//    Score: 62.18%
// 
// 3. Tutorial: Integración con APIs externas
//    Score: 48.91%
?>
C# / .NET
using System.Net.Http;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;

public class RecommendationsApiClient
{
    private readonly HttpClient _client;
    private const string API_URL = "https://apisdom.com/api/v1/recommendations";

    public RecommendationsApiClient(string apiKey)
    {
        _client = new HttpClient();
        _client.DefaultRequestHeaders.Add("X-API-Key", apiKey);
    }

    public async Task<RecommendationsApiResponse> ObtenerRecomendacionesAsync(
        string query, 
        List<string> contents, 
        int topK = 5)
    {
        var content = new StringContent(
            JsonSerializer.Serialize(new { 
                query = query, 
                contents = contents, 
                top_k = topK 
            }),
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
        return JsonSerializer.Deserialize<RecommendationsApiResponse>(json);
    }
}

// IMPORTANTE: La respuesta es ANIDADA - necesitas estas clases
public class RecommendationsApiResponse
{
    [JsonPropertyName("_metadata")]
    public RecommendationsMetadata Metadata { get; set; }
    
    [JsonPropertyName("response")]
    public RecommendationsResult Response { get; set; }
}

public class RecommendationsMetadata
{
    [JsonPropertyName("provider")]
    public string Provider { get; set; }
    
    [JsonPropertyName("request_id")]
    public string RequestId { get; set; }
    
    [JsonPropertyName("timestamp")]
    public string Timestamp { get; set; }
    
    [JsonPropertyName("service")]
    public string Service { get; set; }
}

public class RecommendationsResult
{
    [JsonPropertyName("results")]
    public List<RecommendationItem> Results { get; set; }
    
    [JsonPropertyName("warning")]
    public string? Warning { get; set; }
    
    [JsonPropertyName("info_message")]
    public string? InfoMessage { get; set; }
}

public class RecommendationItem
{
    [JsonPropertyName("item")]
    public string Item { get; set; }
    
    [JsonPropertyName("score")]
    public double Score { get; set; }
    
    [JsonPropertyName("rank")]
    public int Rank { get; set; }
}

// Ejemplo de uso
var client = new RecommendationsApiClient("tu_api_key_aqui");

var cursos = new List<string>
{
    "C# avanzado: LINQ y programación asíncrona",
    "Python para principiantes: Sintaxis básica",
    "ASP.NET Core Web API: RESTful services",
    "JavaScript moderno: ES6+ características",
    "Blazor WebAssembly: Frontend con C#",
    "Entity Framework Core: ORM y migraciones"
};

var apiResponse = await client.ObtenerRecomendacionesAsync(
    "curso de c# para backend",
    cursos,
    3
);

// Acceder a los datos dentro del objeto Response
Console.WriteLine("🎓 Cursos recomendados:\n");
foreach (var rec in apiResponse.Response.Results)
{
    Console.WriteLine($"{rec.Rank}. {rec.Item}");
    Console.WriteLine($"   Similitud: {rec.Score:P2}\n");
}

// Output:
// 🎓 Cursos recomendados:
// 
// 1. C# avanzado: LINQ y programación asíncrona
//    Similitud: 87.65%
// 
// 2. ASP.NET Core Web API: RESTful services
//    Similitud: 82.34%
// 
// 3. Blazor WebAssembly: Frontend con C#
//    Similitud: 71.23%
📊 Casos de Uso Prácticos
1. Motor de Búsqueda Semántica en E-commerce
productos = [
    "Smartphone Samsung Galaxy S24 5G 256GB",
    "iPhone 15 Pro Max 512GB Titanio",
    "Laptop Dell XPS 15 Intel i7 16GB",
    "Tablet iPad Pro 12.9 M2 WiFi",
    "Smartwatch Apple Watch Series 9 GPS",
    "Auriculares Sony WH-1000XM5 Bluetooth",
    "Cámara Canon EOS R6 mirrorless",
    "Monitor LG UltraWide 34 pulgadas"
]

# Usuario busca con lenguaje natural
busqueda_usuario = "teléfono móvil apple con mucha memoria"

api_result = obtener_recomendaciones(busqueda_usuario, productos, 3)
datos = api_result['response']

print("🛍️ Productos que coinciden con tu búsqueda:\n")
for rec in datos['results']:
    print(f"{rec['rank']}. {rec['item']}")
    print(f"   Relevancia: {rec['score']:.2%}\n")

# Output:
# 🛍️ Productos que coinciden con tu búsqueda:
# 
# 1. iPhone 15 Pro Max 512GB Titanio
#    Relevancia: 88.92%
# 
# 2. Smartwatch Apple Watch Series 9 GPS
#    Relevancia: 61.45%
# 
# 3. Smartphone Samsung Galaxy S24 5G 256GB
#    Relevancia: 59.23%
2. Sistema de Recomendación de Artículos Relacionados
async function mostrarArticulosRelacionados(articuloActual, todosLosArticulos) {
  // Filtrar artículo actual para no recomendarlo a sí mismo
  const otrosArticulos = todosLosArticulos.filter(a => a !== articuloActual);
  
  const apiResult = await obtenerRecomendaciones(
    articuloActual,
    otrosArticulos,
    5
  );
  
  // Extraer el objeto 'response' de la API
  const datos = apiResult.response;
  
  // Filtrar solo artículos con score > 0.6 (similitud moderada-alta)
  const relevantes = datos.results.filter(r => r.score > 0.6);
  
  console.log('📰 Artículos relacionados que te pueden interesar:\n');
  relevantes.forEach(rec => {
    console.log(`• ${rec.item}`);
    console.log(`  Similitud: ${(rec.score * 100).toFixed(1)}%\n`);
  });
  
  return relevantes;
}

// Ejemplo
const articulos = [
  'Cómo configurar Docker en producción paso a paso',
  'Introducción a Kubernetes para principiantes',
  'Recetas saludables para el desayuno',
  'CI/CD con GitHub Actions y despliegue automático',
  'Arquitectura de microservicios: Patrones y antipatrones',
  'Guía de viajes: Mejores destinos 2026'
];

mostrarArticulosRelacionados(
  'Guía completa de contenedores Docker',
  articulos
);

// Output:
// 📰 Artículos relacionados que te pueden interesar:
// 
// • Cómo configurar Docker en producción paso a paso
//   Similitud: 89.3%
// 
// • Introducción a Kubernetes para principiantes
//   Similitud: 76.8%
// 
// • Arquitectura de microservicios: Patrones y antipatrones
//   Similitud: 68.2%
// 
// • CI/CD con GitHub Actions y despliegue automático
//   Similitud: 61.5%
3. Clasificación Automática de Tickets de Soporte
def clasificar_ticket(descripcion, categorias_disponibles):
    """Asigna automáticamente un ticket a la categoría más relevante."""
    api_result = obtener_recomendaciones(
        query=descripcion,
        contents=categorias_disponibles,
        top_k=1
    )
    
    datos = api_result['response']
    mejor_categoria = datos['results'][0]
    
    # Determinar confianza de la clasificación
    if mejor_categoria['score'] > 0.75:
        confianza = "Alta"
    elif mejor_categoria['score'] > 0.50:
        confianza = "Media"
    else:
        confianza = "Baja - Requiere revisión manual"
    
    return {
        'categoria': mejor_categoria['item'],
        'score': mejor_categoria['score'],
        'confianza': confianza
    }

# Categorías del sistema
categorias = [
    "Facturación y pagos",
    "Problemas técnicos de login",
    "Consultas sobre funcionalidades",
    "Solicitud de cancelación o reembolso",
    "Errores en la aplicación móvil",
    "Integración con APIs"
]

# Ticket de usuario
ticket = "No puedo acceder a mi cuenta, me dice que la contraseña es incorrecta"

resultado = clasificar_ticket(ticket, categorias)
print(f"📋 Categoría asignada: {resultado['categoria']}")
print(f"🎯 Confianza: {resultado['confianza']} ({resultado['score']:.0%})")

# Output:
# 📋 Categoría asignada: Problemas técnicos de login
# 🎯 Confianza: Alta (91%)
⚠️ Códigos de Error
Código	Significado	Solución
400	Parámetros inválidos (query muy corto, contents vacío, top_k fuera de rango)	Verifica límites: query 3-500 chars, contents 1-100 items, top_k 1-20
401	API Key inválida	Verifica tu API Key en el dashboard
402	Sin créditos disponibles	Consulta planes en apisdom.com/pricing
429	Límite de peticiones excedido	Espera antes de reintentar (ver headers de rate limit)
500	Error interno del servidor	Reintenta en unos segundos. Si persiste, contacta soporte
🔬 Transparencia Técnica
Política de ApisDom: Creemos que los desarrolladores merecen saber exactamente cómo funcionan las APIs que usan. Esta sección documenta los detalles técnicos verificados directamente del código fuente.

Cómo Funciona Internamente
Tu query + contents → Sentence Embeddings → Cosine Similarity → Ranking → Response
                     ↓                     ↓                    ↓
                     all-MiniLM-L6-v2     Scores 0.0-1.0      Top-K ordenado
                     (384 dimensiones)    (asyncio)           (descendente)
Detalles Verificados del Código
Aspecto	Valor Real	Archivo Fuente
Modelo	sentence-transformers/all-MiniLM-L6-v2	ml_service.py
Dimensiones	384 (embedding vector size)	Arquitectura del modelo
Similitud	Cosine similarity entre embeddings	ml_service.py línea 78
Límite de tokens	512 tokens por texto (query y contents)	ml_service.py línea 64
Ejecución	Asyncio (no bloquea)	recommendations.py línea 74
Ordenamiento	Score descendente (mayor a menor)	ml_service.py línea 89
Proceso de Recomendación Paso a Paso
Tokenización: Tu query y cada content se convierten en tokens (máx 512)
Embedding: El modelo genera un vector de 384 dimensiones para cada texto
Similitud: Se calcula cosine similarity entre el embedding de query y cada content
Ranking: Los contenidos se ordenan por score (descendente)
Top-K: Se devuelven los top_k resultados más relevantes
⚠️ Sobre Truncamiento
Si tu query o algún content excede 512 tokens (~380 palabras), será truncado automáticamente. Recibirás un warning en la respuesta indicando que el análisis es parcial.

Recomendación: Para textos largos, extrae los párrafos o secciones más relevantes antes de enviarlos a la API.

📝 Notas Importantes
Sobre el Modelo all-MiniLM-L6-v2
El modelo sentence-transformers/all-MiniLM-L6-v2 está optimizado para inglés y ofrece un excelente balance entre precisión y velocidad.

Características:

✅ Compacto: 384 dimensiones (vs 768 en BERT completo)✅ Compacto: 384 dimensiones (vs 768 en BERT completo)
✅ Rápido: ~10-50ms por embedding
✅ Multilingual limitado: Funciona con español, francés, alemán pero con menor precisión que inglés
✅ Pre-entrenado: No requiere fine-tuning adicional
Limitaciones conocidas:

El modelo captura similitud semántica, NO coincidencia exacta de palabras
Jerga técnica muy específica puede no generalizarse bien
Funciona mejor con oraciones completas que con keywords aisladas
El truncamiento a 512 tokens puede afectar textos muy largos
Mejores casos de uso:

Búsqueda semántica (usuarios buscan con lenguaje natural)
Sistemas de recomendación de contenido
Clasificación de documentos por tema
Detección de duplicados o contenido similar
No recomendado para:

Búsqueda exacta de palabras clave (usa búsqueda tradicional)
Comparación de código fuente (requiere modelos especializados como CodeBERT)
Matching de entidades nombradas exactas (nombres propios, IDs, etc.)
Sobre los Scores de Similitud
Los scores representan cosine similarity entre vectores de embedding:

1.0 = Vectores idénticos (textos iguales o casi idénticos)
0.0 = Vectores ortogonales (sin relación semántica)
Los scores NO son porcentajes de probabilidad, sino medidas de similitud geométrica
Un score de 0.85+ indica alta relevancia semántica
Un score de 0.50-0.70 indica temas relacionados pero distintos
Importante: Los scores son relativos. Un score de 0.60 puede ser muy bueno si los contenidos son diversos, o bajo si todos los contenidos son similares.

Sobre el Tiempo de Respuesta
Depende del número de contents:

1-10 items: ~100-300ms
10-50 items: ~300-800ms
50-100 items: ~800-1500ms
Primera petición tras inactividad: ~20 segundos (cold start)
💬 ¿Necesitas Ayuda?
📧 soporte@apisdom.com

⚖️ Aviso Legal
Nota de Transparencia: Esta API utiliza el modelo de código abierto sentence-transformers/all-MiniLM-L6-v2 de Hugging Face. Los resultados reflejan las capacidades y limitaciones inherentes del modelo, el cual fue optimizado para similitud semántica en inglés. ApisDom no modifica ni re-entrena el modelo base; proporcionamos una infraestructura optimizada para su consumo vía API.

Los scores de similitud (0.0-1.0) representan distancia geométrica entre embeddings, no precisión absoluta. Para aplicaciones críticas, se recomienda validación manual de los resultados, especialmente cuando los scores sean menores a 0.70.

Última actualización de documentación: Enero 2026
