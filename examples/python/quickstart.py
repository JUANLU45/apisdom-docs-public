"""
Ejemplos rápidos de uso de las APIs de Apisdom
Documentación: https://github.com/apisdom/docs
"""

import requests

# Configuración
API_KEY = "tu_api_key_aqui"  # Obtén tu API Key en apisdom.com/dashboard
BASE_URL = "https://apisdom.com"


def ejemplo_sentimiento():
    """Analizar sentimiento de un texto"""
    print("\n🎭 SENTIMENT API")
    print("-" * 40)
    
    response = requests.post(
        f"{BASE_URL}/api/v1/sentiment",
        headers={"X-API-Key": API_KEY},
        json={"text": "¡Este producto es increíble! Muy recomendado."}
    )
    
    if response.status_code == 200:
        result = response.json()
        data = result['response']  # IMPORTANTE: Acceder al objeto anidado
        print(f"Texto: {data['text'][:50]}...")
        print(f"Sentimiento: {data['sentiment']}")
        print(f"Confianza: {data['score']:.0%}")
    else:
        print(f"Error: {response.status_code}")


def ejemplo_moderacion():
    """Detectar contenido tóxico"""
    print("\n🛡️ MODERATION API")
    print("-" * 40)
    
    response = requests.post(
        f"{BASE_URL}/api/v1/moderacion",
        headers={"X-API-Key": API_KEY},
        json={"text": "Gracias por tu excelente trabajo en este proyecto."}
    )
    
    if response.status_code == 200:
        result = response.json()
        data = result['response']  # IMPORTANTE: Acceder al objeto anidado
        print(f"Texto: {data['text'][:50]}...")
        print(f"¿Tóxico?: {'Sí ❌' if data['is_toxic'] else 'No ✅'}")
        print(f"Score: {data['toxicity_score']:.0%}")
    else:
        print(f"Error: {response.status_code}")


def ejemplo_prediccion():
    """Predecir serie temporal"""
    print("\n📈 PREDICTION API")
    print("-" * 40)
    
    # Datos de ejemplo: 15 días de ventas
    datos = {
        "dates": [f"2024-01-{i:02d}" for i in range(1, 16)],
        "values": [100, 105, 102, 108, 115, 112, 120, 118, 125, 130, 128, 135, 140, 138, 145],
        "periods": 5
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/predictions",
        headers={"X-API-Key": API_KEY},
        json=datos
    )
    
    if response.status_code == 200:
        result = response.json()
        data = result['response']  # IMPORTANTE: Acceder al objeto anidado
        mape_text = f"{data['mape']:.1%}" if data['mape'] is not None else "No calculado"
        print(f"Error estimado (MAPE): {mape_text}")
        print("Predicciones:")
        for p in data['predictions']:
            print(f"  {p['date']}: {p['value']:.2f}")
    else:
        print(f"Error: {response.status_code}")


def ejemplo_recomendaciones():
    """Búsqueda semántica y recomendaciones"""
    print("\n🧲 RECOMMENDATIONS API")
    print("-" * 40)
    
    # Datos de ejemplo: búsqueda de productos
    datos = {
        "query": "laptop para programación",
        "contents": [
            "Laptop Dell XPS 15 Intel i7 32GB RAM",
            "Mouse inalámbrico Logitech",
            "Teclado mecánico para gaming",
            "MacBook Pro M2 16GB para desarrollo",
            "Monitor 4K 27 pulgadas",
            "Auriculares Bluetooth cancelación de ruido"
        ],
        "top_k": 3
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/recommendations",
        headers={"X-API-Key": API_KEY},
        json=datos
    )
    
    if response.status_code == 200:
        result = response.json()
        data = result['response']  # IMPORTANTE: Acceder al objeto anidado
        print("Resultados más relevantes:")
        for rec in data['results']:
            print(f"  {rec['rank']}. {rec['item']}")
            print(f"     Similitud: {rec['score']:.1%}")
    else:
        print(f"Error: {response.status_code}")


if __name__ == "__main__":
    print("=" * 50)
    print("📚 EJEMPLOS DE APISDOM APIs")
    print("=" * 50)
    print(f"\n⚠️ Recuerda cambiar API_KEY por tu API Key real")
    print(f"   Obtén tu API Key en: https://apisdom.com/dashboard\n")
    
    ejemplo_sentimiento()
    ejemplo_moderacion()
    ejemplo_prediccion()
    ejemplo_recomendaciones()
    
    print("\n" + "=" * 50)
    print("✅ Ejemplos completados")
    print("📖 Más info: https://github.com/apisdom/docs")
    print("=" * 50)
