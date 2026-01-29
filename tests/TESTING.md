🧪 Testing y Validación
ApisDom · Inteligencia Artificial Transparente

Esta sección documenta las validaciones de calidad ejecutadas en el entorno de producción de ApisDom. Incluye verificación de estado de los microservicios y análisis estático del código backend.

🩺 Estado de los Servicios en Producción
El panel de administración de ApisDom incluye monitorización en tiempo real de todos los microservicios de IA.

Panel de Estado de Servicios ApisDom

Dashboard de monitorización mostrando los 4 microservicios en estado HEALTHY: Sentiment API (38ms), Moderation API (35ms), Prediction API (39ms) y MaaS (38ms). Cada servicio muestra su endpoint de health check y la respuesta JSON con el estado del modelo cargado.

Servicios Monitorizados
Servicio	Estado	Latencia	Modelo
Sentiment API	🟢 HEALTHY	38ms	DistilBERT (SST-2)
Moderation API	🟢 HEALTHY	35ms	Toxic-BERT
Prediction API	🟢 HEALTHY	39ms	Chronos-2 (Amazon)
Recommendations API	🟢 HEALTHY	42ms	all-MiniLM-L6-v2
MaaS	🟢 HEALTHY	38ms	v1.0.0 (production)
Health Check Response
Cada servicio expone un endpoint de health check que devuelve:

{
  "status": "healthy",
  "model_loaded": true,
  "service": "sentiment"
}
🔑 Comprobador de APIs
El panel de usuario de ApisDom incluye un Comprobador de APIs que permite verificar la conexión y validez de tu API Key con cualquiera de nuestros microservicios antes de integrarlos en tu aplicación.

Comprobador de API de Predicciones en ApisDom

Comprobador de APIs de ApisDom verificando el servicio de Predicciones. La interfaz muestra tres paneles: respuesta JSON del microservicio con predicciones de series temporales, validador de API Key confirmando autenticación exitosa, y ejemplo de código Python listo para integración.

Funcionalidades del Comprobador
Función	Descripción
Comprobar Salud	Verifica que el microservicio está operativo (gratuito)
Validar API Key	Confirma que tu clave es válida y tiene créditos disponibles (consume 1 crédito)
Ver Respuesta JSON	Muestra la respuesta completa del microservicio con metadatos
Ver Código Python	Genera código de ejemplo listo para copiar e integrar
🔍 Validación de Calidad del Código
Para garantizar la estabilidad y seguridad de los microservicios, el código se somete a validaciones automatizadas antes de cada despliegue.

Terminal mostrando validación MyPy y Ruff

Terminal de desarrollo ejecutando MyPy (verificación de tipado estricto) y Ruff (linter de calidad y seguridad) sobre todos los paquetes del monorepo. Todos los checks pasan sin errores.

Herramientas Utilizadas
Herramienta	Propósito	Configuración
MyPy	Verificación de tipado estático	--strict --ignore-missing-imports
Ruff	Linter de calidad y seguridad	--select=E,W,F,B,C90,I,N,UP,S
Resultados de Validación
MyPy - Tipado Estricto
Paquete	Archivos	Estado
packages/sentiment-api	11 source files	✅ Success: no issues found
packages/moderation-api	11 source files	✅ Success: no issues found
packages/prediction-api	11 source files	✅ Success: no issues found
packages/api-core	23 source files	✅ Success: no issues found
packages/maas	11 source files	✅ Success: no issues found
Ruff - Calidad y Seguridad
Paquete	Reglas Verificadas	Estado
packages/sentiment-api	E, W, F, B, C90, I, N, UP, S	✅ All checks passed
packages/moderation-api	E, W, F, B, C90, I, N, UP, S	✅ All checks passed
packages/prediction-api	E, W, F, B, C90, I, N, UP, S	✅ All checks passed
packages/api-core	E, W, F, B, C90, I, N, UP, S	✅ All checks passed
packages/maas	E, W, F, B, C90, I, N, UP, S	✅ All checks passed
Reglas de Ruff Aplicadas
Código	Categoría	Descripción
E	pycodestyle errors	Errores de estilo PEP 8
W	pycodestyle warnings	Advertencias de estilo
F	Pyflakes	Errores lógicos y variables no usadas
B	flake8-bugbear	Bugs potenciales y malas prácticas
C90	mccabe	Complejidad ciclomática
I	isort	Ordenación de imports
N	pep8-naming	Convenciones de nombres
UP	pyupgrade	Modernización de sintaxis Python
S	flake8-bandit	Vulnerabilidades de seguridad
🔐 Nota de Seguridad
⚠️ Importante: En los ejemplos de código de la documentación, sustituya siempre tu_api_key_aqui por su clave privada obtenida en el panel de administración. Nunca comparta su API Key públicamente.

📊 Métricas de Calidad
Métrica	Valor	Objetivo
Cobertura de tipos	100%	≥ 95%
Errores de linting	0	0
Vulnerabilidades de seguridad	0	0
Complejidad ciclomática	Dentro de límites	≤ 10 por función
Tiempo de respuesta (p95)	< 500ms	< 1000ms
Última actualización: Enero 2026
