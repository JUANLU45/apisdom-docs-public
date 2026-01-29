🔭 Prediction API (Forecasting con Chronos-2 Amazon)
ApisDom · Inteligencia Artificial Transparente

Esta API utiliza Chronos-2 (modelo pre-entrenado de Amazon Science para forecasting zero-shot) para generar predicciones precisas de series temporales con intervalos de confianza del 90%.

⚠️ Limitaciones Conocidas (Leer antes de usar)
Modelo Pre-entrenado: Chronos-2 es zero-shot (no entrena en cada petición). Los tiempos de respuesta son rápidos (1-5 segundos).
Datos Mínimos Requeridos: Se requieren al menos 10 puntos de datos. Para predicciones confiables, se recomiendan 30+ puntos.
Horizonte Máximo: Predicciones limitadas a 365 períodos en el futuro.
Detección de Estacionalidad: Automáticamente aprendida del contexto histórico (sin configuración manual).
Validación MAPE: Usa el parámetro validate_periods para obtener MAPE real mediante backtesting.
Casos de Uso Recomendados
✅ Pronóstico de ventas e ingresos
✅ Predicción de tráfico web
✅ Gestión de inventario y planificación de demanda
✅ Planificación de recursos y capacidad
✅ Proyecciones de presupuesto

Casos de Uso NO Recomendados
❌ Predicción de precios de bolsa o criptomonedas (muy volátiles)
❌ Extrapolación de un solo punto de datos
❌ Datos sin patrón temporal

📍 Información General
Propiedad	Valor
URL Base	https://apisdom.com/api/v1
Método	POST
Autenticación	API Key (Header X-API-Key)
Tipo de Crédito	prediction
Coste por llamada	1 crédito
Motor IA	Chronos-2 (Amazon Science zero-shot forecasting)
Límites de datos	Mínimo 10, máximo 5000 puntos de datos
Horizonte máximo	365 períodos
Intervalos de confianza	90% (quantiles 5% y 95%)
📊 Headers Informativos
La API devuelve headers que te permiten controlar tu consumo:

Header	Descripción
X-RateLimit-Limit	Tu límite de peticiones por minuto
X-RateLimit-Remaining	Peticiones restantes en la ventana actual
Retry-After	Segundos a esperar si recibes 429
❄️ Cold Start
Para optimizar costes, los microservicios de IA escalan a cero cuando no hay actividad.

💡 Nota: La primera petición puede tardar más de lo normal (hasta 20-30 segundos) mientras el servicio arranca. Las peticiones siguientes serán más rápidas (2-15 segundos dependiendo del tamaño de datos) mientras el servicio permanezca activo.

💳 Planes y Precios
Consulta los planes disponibles y precios actualizados en: apisdom.com/pricing

🔐 Autenticación
Todas las peticiones requieren tu API Key en el header X-API-Key:

X-API-Key: tu_api_key_aqui
Puedes obtener tu API Key desde el panel de usuario en apisdom.com/dashboard.

🏥 Health Check
Endpoint para verificar que el servicio está disponible. No requiere autenticación.

GET https://apisdom.com/api/health/predicciones
Response (200 OK)
{
  "status": "healthy",
  "model": "chronos-2",
  "service": "prediction"
}
📥 Endpoint: Generar Predicción
POST https://apisdom.com/api/v1/predictions
Request Body
Campo	Tipo	Requerido	Default	Descripción
dates	string[]	✅ Sí	-	Lista de fechas en formato YYYY-MM-DD. Mínimo 10, máximo 5000.
values	float[]	✅ Sí	-	Lista de valores numéricos correspondientes. Debe tener la misma longitud que dates.
periods	int	❔ Opcional	7	Número de periodos futuros a predecir. Mínimo 1, máximo 365.
validate_periods	int	❔ Opcional	null	Períodos para backtesting MAPE (1-30). Si se proporciona, retorna MAPE real.
Validaciones Importantes
dates y values deben tener exactamente la misma longitud
Mínimo 10 puntos de datos (para contexto histórico suficiente)
Máximo 5000 puntos de datos
Fechas deben estar en orden cronológico
Los valores pueden ser enteros o decimales
Ejemplo de Request
{
  "dates": [
    "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05",
    "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
    "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14", "2026-01-15"
  ],
  "values": [
    120.5, 135.2, 128.7, 142.1, 155.3,
    148.9, 160.0, 172.4, 165.8, 180.2,
    175.6, 188.9, 195.3, 201.7, 210.5
  ],
  "periods": 7
}
Response Exitosa (200 OK)
La respuesta es ANIDADA con dos objetos principales: _metadata y response.

{
  "_metadata": {
    "provider": "ApisDom",
    "tagline": "Inteligencia artificial transparente",
    "website": "https://apisdom.com",
    "timestamp": "2026-01-21T12:30:00.000Z",
    "service": "Time Series Prediction",
    "channel": "ApisDom Platform",
    "request_id": "pred_1768954704623_abc123",
    "documentation": "https://apisdom.com/documentacion"
  },
  "response": {
    "predictions": [
      {"date": "2026-01-16", "value": 218.34, "lower": 196.51, "upper": 240.17},
      {"date": "2026-01-17", "value": 225.12, "lower": 202.61, "upper": 247.63},
      {"date": "2026-01-18", "value": 231.89, "lower": 208.70, "upper": 255.08},
      {"date": "2026-01-19", "value": 238.45, "lower": 214.61, "upper": 262.30},
      {"date": "2026-01-20", "value": 245.01, "lower": 220.51, "upper": 269.51},
      {"date": "2026-01-21", "value": 251.78, "lower": 226.60, "upper": 276.96},
      {"date": "2026-01-22", "value": 258.34, "lower": 232.51, "upper": 284.17}
    ],
    "mape": null,
    "quality_warning": null,
    "info_message": null
  }
}
Campos de la Respuesta
Nivel Raíz:

Campo	Tipo	Descripción
_metadata	object	Información del proveedor y tracking de la petición
response	object	El resultado de la predicción
Dentro de _metadata:

Campo	Tipo	Descripción
provider	string	Siempre "ApisDom"
timestamp	string	Timestamp ISO 8601 de la petición
request_id	string	Identificador único de esta petición
service	string	Nombre del servicio ("Time Series Prediction")
channel	string	Canal de distribución ("ApisDom Platform")
Dentro de response:

Campo	Tipo	Descripción
predictions	array	Lista de predicciones con fecha y valores
predictions[].date	string	Fecha predicha en formato YYYY-MM-DD
predictions[].value	float	Valor predicho (mediana, percentil 50%)
predictions[].lower	float	Límite inferior del intervalo de confianza 90% (percentil 5%)
predictions[].upper	float	Límite superior del intervalo de confianza 90% (percentil 95%)
mape	float | null	Mean Absolute Percentage Error. Retorna valor REAL solo si se proporcionó validate_periods, de lo contrario null.
quality_warning	string | null	Aviso si hay datos insuficientes para validación MAPE (requiere parámetro validate_periods)
info_message	string | null	Para usuarios free tier: aviso de cold start. null para planes de pago.
Sobre intervalos de confianza: Los campos lower y upper representan intervalos de confianza del 90% calculados mediante regresión cuantílica con Chronos-2 (percentiles 5% y 95%). Esto significa que hay un 90% de probabilidad de que el valor real caiga dentro del rango [lower, upper].

Interpretando el MAPE
El MAPE (Mean Absolute Percentage Error) se devuelve como valor decimal (0.0 a 1.0):

MAPE (valor)	Error (%)	Interpretación	Confiabilidad
< 0.05	< 5%	Excelente	⭐⭐⭐⭐⭐ Muy alta
0.05-0.10	5-10%	Bueno	⭐⭐⭐⭐ Alta
0.10-0.20	10-20%	Aceptable	⭐⭐⭐ Media
0.20-0.40	20-40%	Regular	⭐⭐ Baja
> 0.40	> 40%	Deficiente	⭐ Muy baja - Considera usar más datos
⚠️ Importante: El MAPE solo se calcula cuando proporcionas validate_periods. Sin él, mape será null. Para obtener MAPE real, usa backtesting:

{
  "dates": ["2026-01-01", "2026-01-02", ..., "2026-01-30"],
  "values": [120.5, 135.2, ..., 210.5],
  "periods": 7,
  "validate_periods": 5
}
💻 Ejemplos de Código
Python
import requests
from typing import List

API_URL = "https://apisdom.com/api/v1/predictions"
API_KEY = "tu_api_key_aqui"

def predecir(fechas: List[str], valores: List[float], periodos: int = 7) -> dict:
    """
    Genera predicciones para una serie temporal.
    
    Args:
        fechas: Lista de fechas en formato 'YYYY-MM-DD'
        valores: Lista de valores numéricos
        periodos: Número de periodos futuros a predecir (1-365)
    
    Returns:
        dict con _metadata y response conteniendo predictions y mape
    """
    if len(fechas) != len(valores):
        raise ValueError("fechas y valores deben tener la misma longitud")
    if len(fechas) < 10:
        raise ValueError("Se necesitan al menos 10 puntos de datos")
    if not 1 <= periodos <= 365:
        raise ValueError("periodos debe estar entre 1 y 365")
    
    response = requests.post(
        API_URL,
        headers={
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "dates": fechas,
            "values": valores,
            "periods": periodos
        }
    )
    
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 402:
        raise Exception("Sin créditos. Consulta planes en apisdom.com/pricing")
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")

# Ejemplo de uso
fechas = [
    "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05",
    "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
    "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14", "2026-01-15"
]
valores = [120.5, 135.2, 128.7, 142.1, 155.3, 148.9, 160.0, 172.4, 165.8, 180.2, 175.6, 188.9, 195.3, 201.7, 210.5]

resultado = predecir(fechas, valores, periodos=7)

# IMPORTANTE: Acceder a los datos dentro del objeto 'response'
datos = resultado['response']
if datos['mape'] is not None:
    print(f"MAPE: {datos['mape']:.1%}")
else:
    print("MAPE: No calculado (usa validate_periods para obtener MAPE real)")
print(f"Request ID: {resultado['_metadata']['request_id']}")
print("\nPredicciones:")
for pred in datos['predictions']:
    print(f"  {pred['date']}: {pred['value']:.2f} [{pred['lower']:.2f} - {pred['upper']:.2f}]")

# Output (sin validate_periods):
# MAPE: No calculado (usa validate_periods para obtener MAPE real)
# Request ID: pred_1768954704623_abc123
# 
# Predicciones:
#   2026-01-16: 218.34 [196.51 - 240.17]
#   2026-01-17: 225.12 [202.61 - 247.63]
#   ...
JavaScript / Node.js
const API_URL = 'https://apisdom.com/api/v1/predictions';
const API_KEY = 'tu_api_key_aqui';

async function predecir(fechas, valores, periodos = 7) {
  /**
   * Genera predicciones para una serie temporal.
   * @param {string[]} fechas - Lista de fechas 'YYYY-MM-DD'
   * @param {number[]} valores - Lista de valores numéricos
   * @param {number} periodos - Periodos a predecir (1-365)
   * @returns {Promise<Object>} - Resultado con _metadata y response
   */
  if (fechas.length !== valores.length) {
    throw new Error('fechas y valores deben tener la misma longitud');
  }
  if (fechas.length < 10) {
    throw new Error('Se necesitan al menos 10 puntos de datos');
  }
  if (periodos < 1 || periodos > 365) {
    throw new Error('periodos debe estar entre 1 y 365');
  }

  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'X-API-Key': API_KEY,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ dates: fechas, values: valores, periods: periodos })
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
const fechas = [
  '2026-01-01', '2026-01-02', '2026-01-03', '2026-01-04', '2026-01-05',
  '2026-01-06', '2026-01-07', '2026-01-08', '2026-01-09', '2026-01-10',
  '2026-01-11', '2026-01-12', '2026-01-13', '2026-01-14', '2026-01-15'
];
const valores = [120.5, 135.2, 128.7, 142.1, 155.3, 148.9, 160.0, 172.4, 165.8, 180.2, 175.6, 188.9, 195.3, 201.7, 210.5];

predecir(fechas, valores, 7)
  .then(resultado => {
    // IMPORTANTE: Acceder al objeto 'response' anidado
    const datos = resultado.response;
    if (datos.mape !== null) {
      console.log(`MAPE: ${(datos.mape * 100).toFixed(1)}%`);
    } else {
      console.log('MAPE: No calculado (usa validate_periods para obtener MAPE real)');
    }
    console.log(`Request ID: ${resultado._metadata.request_id}`);
    console.log('\nPredicciones:');
    datos.predictions.forEach(p => {
      console.log(`  ${p.date}: ${p.value.toFixed(2)} [${p.lower.toFixed(2)} - ${p.upper.toFixed(2)}]`);
    });
  })
  .catch(console.error);
cURL
curl -X POST "https://apisdom.com/api/v1/predictions" \
  -H "X-API-Key: tu_api_key_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "dates": [
      "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05",
      "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
      "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14", "2026-01-15"
    ],
    "values": [120.5, 135.2, 128.7, 142.1, 155.3, 148.9, 160.0, 172.4, 165.8, 180.2, 175.6, 188.9, 195.3, 201.7, 210.5],
    "periods": 7
  }'

# La respuesta incluye _metadata y response anidados:
# {
#   "_metadata": { "provider": "ApisDom", "request_id": "...", ... },
#   "response": { "predictions": [...], "mape": null, ... }
# }
PHP
<?php
$api_url = 'https://apisdom.com/api/v1/predictions';
$api_key = 'tu_api_key_aqui';

function predecir($fechas, $valores, $periodos = 7) {
    global $api_url, $api_key;
    
    // Validaciones
    if (count($fechas) !== count($valores)) {
        throw new Exception('fechas y valores deben tener la misma longitud');
    }
    if (count($fechas) < 10) {
        throw new Exception('Se necesitan al menos 10 puntos de datos');
    }
    if ($periodos < 1 || $periodos > 365) {
        throw new Exception('periodos debe estar entre 1 y 365');
    }
    
    $ch = curl_init($api_url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_POST => true,
        CURLOPT_HTTPHEADER => [
            'X-API-Key: ' . $api_key,
            'Content-Type: application/json'
        ],
        CURLOPT_POSTFIELDS => json_encode([
            'dates' => $fechas,
            'values' => $valores,
            'periods' => $periodos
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

// Ejemplo de uso
$fechas = [
    '2026-01-01', '2026-01-02', '2026-01-03', '2026-01-04', '2026-01-05',
    '2026-01-06', '2026-01-07', '2026-01-08', '2026-01-09', '2026-01-10',
    '2026-01-11', '2026-01-12', '2026-01-13', '2026-01-14', '2026-01-15'
];
$valores = [120.5, 135.2, 128.7, 142.1, 155.3, 148.9, 160.0, 172.4, 165.8, 180.2, 175.6, 188.9, 195.3, 201.7, 210.5];

try {
    $resultado = predecir($fechas, $valores, 7);
    
    // IMPORTANTE: Acceder al objeto 'response' anidado
    $datos = $resultado['response'];
    if ($datos['mape'] !== null) {
        echo "MAPE: " . number_format($datos['mape'] * 100, 1) . "%\n";
    } else {
        echo "MAPE: No calculado (usa validate_periods para obtener MAPE real)\n";
    }
    echo "Request ID: " . $resultado['_metadata']['request_id'] . "\n\n";
    
    echo "Predicciones:\n";
    foreach ($datos['predictions'] as $pred) {
        echo "  {$pred['date']}: " . number_format($pred['value'], 2) . 
             " [" . number_format($pred['lower'], 2) . " - " . number_format($pred['upper'], 2) . "]\n";
    }
} catch (Exception $e) {
    echo "Error: " . $e->getMessage() . "\n";
}
?>
C# / .NET
using System.Net.Http;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;

public class PredictionApiClient
{
    private readonly HttpClient _client;
    private const string API_URL = "https://apisdom.com/api/v1/predictions";

    public PredictionApiClient(string apiKey)
    {
        _client = new HttpClient();
        _client.DefaultRequestHeaders.Add("X-API-Key", apiKey);
    }

    public async Task<PredictionApiResponse> PredecirAsync(
        List<string> fechas, 
        List<double> valores, 
        int periodos = 7)
    {
        // Validaciones
        if (fechas.Count != valores.Count)
            throw new ArgumentException("fechas y valores deben tener la misma longitud");
        if (fechas.Count < 10)
            throw new ArgumentException("Se necesitan al menos 10 puntos de datos");
        if (periodos < 1 || periodos > 365)
            throw new ArgumentException("periodos debe estar entre 1 y 365");

        var request = new { dates = fechas, values = valores, periods = periodos };
        var content = new StringContent(
            JsonSerializer.Serialize(request),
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
        return JsonSerializer.Deserialize<PredictionApiResponse>(json);
    }
}

// IMPORTANTE: La respuesta es ANIDADA - necesitas estas clases
public class PredictionApiResponse
{
    [JsonPropertyName("_metadata")]
    public PredictionMetadata Metadata { get; set; }
    
    [JsonPropertyName("response")]
    public PredictionResult Response { get; set; }
}

public class PredictionMetadata
{
    [JsonPropertyName("provider")]
    public string Provider { get; set; }
    
    [JsonPropertyName("request_id")]
    public string RequestId { get; set; }
    
    [JsonPropertyName("timestamp")]
    public string Timestamp { get; set; }
}

public class PredictionResult
{
    [JsonPropertyName("predictions")]
    public List<Prediction> Predictions { get; set; }
    
    [JsonPropertyName("mape")]
    public double? Mape { get; set; }  // Nullable - solo se establece si se proporcionó validate_periods
    
    [JsonPropertyName("quality_warning")]
    public string? QualityWarning { get; set; }
    
    [JsonPropertyName("info_message")]
    public string? InfoMessage { get; set; }
}

public class Prediction
{
    [JsonPropertyName("date")]
    public string Date { get; set; }
    
    [JsonPropertyName("value")]
    public double Value { get; set; }
    
    [JsonPropertyName("lower")]
    public double Lower { get; set; }
    
    [JsonPropertyName("upper")]
    public double Upper { get; set; }
}

// Ejemplo de uso
var client = new PredictionApiClient("tu_api_key_aqui");

var fechas = new List<string> {
    "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05",
    "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
    "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14", "2026-01-15"
};
var valores = new List<double> { 120.5, 135.2, 128.7, 142.1, 155.3, 148.9, 160.0, 172.4, 165.8, 180.2, 175.6, 188.9, 195.3, 201.7, 210.5 };

var apiResponse = await client.PredecirAsync(fechas, valores, 7);

// Acceder a los datos dentro del objeto Response
if (apiResponse.Response.Mape.HasValue)
    Console.WriteLine($"MAPE: {apiResponse.Response.Mape:P1}");
else
    Console.WriteLine("MAPE: No calculado (usa validate_periods para obtener MAPE real)");
Console.WriteLine($"Request ID: {apiResponse.Metadata.RequestId}");
Console.WriteLine("\nPredicciones:");
foreach (var pred in apiResponse.Response.Predictions)
{
    Console.WriteLine($"  {pred.Date}: {pred.Value:N2} [{pred.Lower:N2} - {pred.Upper:N2}]");
}
📊 Casos de Uso Prácticos
1. Sistema de Pronóstico de Ventas
def pronosticar_ventas(datos_historicos, dias_adelante=30):
    """
    Genera pronóstico de ventas con análisis de tendencia.
    """
    api_result = predecir(
        datos_historicos['fechas'],
        datos_historicos['valores'],
        dias_adelante
    )
    
    # Acceder al objeto 'response' anidado
    datos = api_result['response']
    
    # Calcular métricas
    valores_historicos = datos_historicos['valores']
    valores_predichos = [p['value'] for p in datos['predictions']]
    
    promedio_historico = sum(valores_historicos) / len(valores_historicos)
    promedio_predicho = sum(valores_predichos) / len(valores_predichos)
    
    cambio_porcentaje = ((promedio_predicho - promedio_historico) / promedio_historico) * 100
    
    # Detectar tendencia
    if cambio_porcentaje > 10:
        tendencia = "📈 CRECIMIENTO FUERTE"
    elif cambio_porcentaje > 3:
        tendencia = "📈 Crecimiento moderado"
    elif cambio_porcentaje > -3:
        tendencia = "➡️ Estable"
    elif cambio_porcentaje > -10:
        tendencia = "📉 Declive moderado"
    else:
        tendencia = "📉 DECLIVE FUERTE"
    
    return {
        'predicciones': datos['predictions'],
        'mape': datos['mape'],
        'analisis': {
            'tendencia': tendencia,
            'cambio_porcentaje': f"{cambio_porcentaje:+.1f}%",
            'total_proyectado': sum(valores_predichos)
        }
    }
2. Predicción de Inventario con Alertas
async function predecirInventario(productId, stockActual, historialVentas) {
  /**
   * Predice cuándo se agotará el inventario y recomienda reposición.
   */
  const apiResult = await predecir(
    historialVentas.fechas,
    historialVentas.valores,
    30  // Predecir 30 días
  );
  
  // Acceder al objeto 'response' anidado
  const datos = apiResult.response;
  
  // Simular consumo de inventario
  let stockRestante = stockActual;
  let diasHastaAgotarse = null;
  
  for (let i = 0; i < datos.predictions.length; i++) {
    const pred = datos.predictions[i];
    stockRestante -= pred.value;
    
    if (stockRestante <= 0 && diasHastaAgotarse === null) {
      diasHastaAgotarse = i + 1;
    }
  }
  
  // Calcular nivel de alerta
  let alerta;
  if (diasHastaAgotarse !== null && diasHastaAgotarse <= 7) {
    alerta = { nivel: 'CRITICO', emoji: '🔴', mensaje: '¡Reponer inmediatamente!' };
  } else if (diasHastaAgotarse !== null && diasHastaAgotarse <= 14) {
    alerta = { nivel: 'ALTO', emoji: '🟠', mensaje: 'Planificar reposición esta semana' };
  } else if (diasHastaAgotarse !== null && diasHastaAgotarse <= 21) {
    alerta = { nivel: 'MEDIO', emoji: '🟡', mensaje: 'Considerar reposición pronto' };
  } else {
    alerta = { nivel: 'BAJO', emoji: '🟢', mensaje: 'Nivel de stock saludable' };
  }
  
  return { productId, stockActual, diasHastaAgotarse, alerta };
}
3. Dashboard Multi-Métrica
def crear_dashboard_metricas(metricas_historicas, nombres_metricas):
    """
    Crea un dashboard con múltiples métricas y sus proyecciones.
    """
    resultados = []
    
    for nombre, datos in zip(nombres_metricas, metricas_historicas.values()):
        try:
            api_result = predecir(datos['fechas'], datos['valores'], 7)
            pred_data = api_result['response']  # Acceder al response anidado
            
            historico = datos['valores']
            proyectado = [p['value'] for p in pred_data['predictions']]
            
            resultados.append({
                'Métrica': nombre,
                'Promedio Histórico': f"{sum(historico)/len(historico):,.1f}",
                'Proyección 7 días': f"{sum(proyectado)/7:,.1f}",
                'MAPE': f"{pred_data['mape']:.3f}" if pred_data['mape'] is not None else "N/A",
                'Estado': '⚠️' if pred_data.get('quality_warning') else '✅'
            })
        except Exception as e:
            resultados.append({'Métrica': nombre, 'Error': str(e)})
    
    return resultados
⚠️ Códigos de Error
Código	Significado	Solución
400	Datos inválidos	Verifica: mínimo 10 puntos, fechas=valores longitud, periodos 1-365, formato fecha YYYY-MM-DD
401	API Key inválida	Verifica tu API Key en el dashboard
402	Sin créditos disponibles	Consulta planes en apisdom.com/pricing
429	Límite de peticiones excedido	Espera antes de reintentar (ver header Retry-After)
500	Error interno del servidor	Reintenta en unos segundos. Si persiste, contacta soporte
🔬 Transparencia Técnica
Política de ApisDom: Creemos que los desarrolladores merecen saber exactamente cómo funcionan las APIs que usan. Esta sección documenta los detalles técnicos verificados directamente del código fuente.

Cómo Funciona Internamente
Tus datos → Tensor → Inferencia Chronos-2 (zero-shot) → Predicción → MAPE (si validate_periods)
          ↓         ↓                                    ↓             ↓
          torch     modelo pre-entrenado                 predict_      backtesting
          tensor    (no entrena)                         quantiles     validación
Detalles Verificados del Código
Aspecto	Valor Real	Archivo Fuente
Motor	Chronos-2 (Amazon Science)	prediction_service.py
Tipo	Zero-shot (pre-entrenado, no entrena por petición)	prediction_service.py
Modelo	amazon/chronos-2	prediction_service.py
Intervalos de confianza	quantile_levels=[0.05, 0.5, 0.95] (90% confianza)	prediction_service.py
Dispositivo	CPU (CUDA si disponible)	prediction_service.py
Cálculo MAPE	Backtesting (via validate_periods)	prediction_service.py
Cálculo del MAPE
# Código real (prediction_service.py) - Verificado 24 enero 2026
def _calculate_mape(self, actual: list[float], predicted: list[float]) -> float | None:
    """
    MAPE = (1/n) × Σ |actual - predicted| / |actual|
    """
    if len(actual) != len(predicted):
        return None

    # Filtrar valores donde actual != 0 (evitar división por cero)
    valid_pairs = [(a, p) for a, p in zip(actual, predicted, strict=True) if a != 0]

    if not valid_pairs:
        return None

    errors = [abs(a - p) / abs(a) for a, p in valid_pairs]
    return round(sum(errors) / len(errors), 4)
Importante: El MAPE se calcula via backtesting cuando se proporciona validate_periods. La API reserva los últimos N valores como ground truth, predice usando el resto, y compara.

Implicación: Si tus datos históricos tienen muchos ceros, el MAPE será null (división por cero evitada).

Por Qué lower y upper Pueden Ser Diferentes a value
Los intervalos de confianza están implementados mediante regresión cuantílica:

# Código real (prediction_service.py)
quantiles, mean = pipeline.predict_quantiles(
    inputs=context,
    prediction_length=periods,
    quantile_levels=[0.05, 0.5, 0.95]  # Genera percentiles 5%, 50% y 95%
)

# Extrae valores:
lower = quantiles_array[i, 0]  # Percentil 5% (límite inferior)
value = predictions_array[i]    # Media/mediana
upper = quantiles_array[i, 2]  # Percentil 95% (límite superior)
Interpretación de tu resultado:

{
  "date": "2026-01-18",
  "value": 322.15,  // Valor más probable (mediana)
  "lower": 275.44,  // 5% prob. de estar por debajo
  "upper": 450.71   // 5% prob. de estar por encima
}
Esto significa: Hay 90% de confianza de que el valor real estará entre 275.44 y 450.71.

Fallback conservador: Si los datos son demasiado erráticos para calcular quantiles confiables, usamos ±10%:

# Fallback si quantiles no disponibles
lower_val = value * 0.9  # -10%
upper_val = value * 1.1  # +10%
📝 Notas Importantes
Sobre el MAPE
El MAPE (Mean Absolute Percentage Error) se devuelve como decimal (0.0 a 1.0):

mape: 0.05 = 5% de error (excelente)
mape: 0.15 = 15% de error (aceptable)
mape: 0.40 = 40% de error (considera usar más datos)
mape: null = No se solicitó validación (usa validate_periods para obtener MAPE real)
Para obtener MAPE REAL: Incluye validate_periods en tu petición (1-30). Esto realiza backtesting reservando los últimos N valores como ground truth.

Para convertir a porcentaje: mape * 100

Sobre la Calidad de las Predicciones
Factor	Impacto	Recomendación
Cantidad de datos	Alto	Mínimo 30 puntos para predicciones confiables
Regularidad temporal	Alto	Usa frecuencia consistente (diaria, semanal)
Valores atípicos	Medio	Limpia outliers antes de enviar
Estacionalidad	Medio	Incluye al menos 1 ciclo completo
Tendencia clara	Alto	Series con tendencia tienen mejor MAPE
Cuando el quality_warning Aparece
Recibirás quality_warning cuando:

validate_periods está especificado pero hay datos insuficientes para backtesting
Datos mínimos requeridos: validate_periods + 10 puntos (10 para training, resto para validación)
Ejemplo: Si validate_periods: 7, necesitas al menos 17 puntos de datos
Importante: Sin validate_periods, no se genera ningún quality_warning (y mape es null).

Tiempo de Respuesta
Puntos de Datos	Tiempo Estimado
10-100	< 2 segundos
100-1000	2-5 segundos
1000-5000	5-15 segundos
Nota: La primera petición del día puede tener ~20-30s de latencia adicional (cold start).

💬 ¿Necesitas Ayuda?
📧 soporte@apisdom.com

⚖️ Aviso Legal
Nota de Transparencia: Esta API utiliza el modelo de código abierto Chronos-2 de Amazon Science para pronósticos de series temporales. Los resultados reflejan las capacidades y limitaciones inherentes del modelo. ApisDom proporciona una interfaz optimizada para consumo vía API.

Las predicciones son estimaciones estadísticas basadas en patrones históricos. No deben usarse como única base para decisiones de negocio críticas. Para aplicaciones de alto riesgo, se recomienda validación adicional.

Los intervalos de confianza (lower/upper) representan límites de probabilidad del 90%, no garantías. Los valores reales pueden caer fuera de estos rangos el 10% de las veces.

Última actualización de documentación: 24 de enero de 2026
