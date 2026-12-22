# Clasificador de incidencias informáticas

Demo de aprendizaje supervisado que lee la descripción de una incidencia escrita en español y predice a qué categoría pertenece (por ejemplo, "no me conecta la VPN" → Red).

Actividad 1.1 de Modelos de Inteligencia Artificial: uso de IA en el entorno laboral.

## 1. Problema que resuelve

En un servicio de soporte, alguien tiene que leer cada incidencia y decidir qué equipo la atiende. Esta demo propone la categoría automáticamente a partir del texto.

**Funcionalidad mínima (MVP):**

- Entrenar un modelo con incidencias etiquetadas.
- Medir su rendimiento con datos que no ha visto.
- Clasificar una incidencia nueva desde la terminal.

## 2. Requisitos e instalación

- Python 3.14
- [uv](https://docs.astral.sh/uv/)

```powershell
git clone <URL-DEL-REPOSITORIO>
cd act1.1_clasificador_incidencias
uv sync
```

## 3. Ejecución de la demo

_Pendiente (paso 3)._

## 4. Herramientas de IA

He seleccionado dos herramientas de categorías distintas: un agente de programación y un asistente integrado en el editor, que uso sobre todo para pruebas.

### 4.1. Comparativa

| | Claude Code | GitHub Copilot |
|---|---|---|
| **Categoría** | Programación agéntica y planificación | Asistente de código en el IDE y generación de pruebas |
| **Propósito** | Planificar una tarea, escribir código en varios archivos y ejecutar comandos | Sugerir código mientras se escribe, explicar fragmentos y proponer pruebas |
| **Integración** | Terminal, extensión de VS Code y JetBrains, aplicación de escritorio y web [1] | VS Code y otros editores, y GitHub [3] |
| **Coste** | La mayoría de sus versiones exigen suscripción a Claude o cuenta de API [1] | Plan gratuito con 2000 autocompletados al mes y una cantidad limitada de créditos de IA. Plan gratuito para estudiantes verificados [3] |
| **Ventajas** | Trabaja con el contexto de todo el proyecto y puede comprobar lo que escribe ejecutándolo | No obliga a salir del editor y es rápido para tareas pequeñas |
| **Limitaciones** | Puede hacer muchos cambios de golpe, difíciles de revisar | El plan gratuito tiene límites mensuales y no permite elegir modelo [3] |
| **Privacidad** | En cuentas personales, los datos se usan para entrenar modelos si el ajuste está activado. Se conservan 5 años con él activado y 30 días sin él [2] | En los planes Free, Pro y Pro+, las interacciones se usan para entrenar modelos salvo que se desactive en los ajustes [4] |

### 4.2. Riesgos y cómo los controlo

- **Alucinaciones:** la IA puede inventar funciones o dar por bueno un resultado incorrecto. Ejecuto cada archivo antes de subirlo.
- **Calidad y mantenibilidad:** no subo código que no sepa explicar. Prefiero archivos cortos y pocas dependencias.
- **Pruebas engañosas:** si la IA deduce el resultado esperado a partir del propio código, la prueba puede dar por bueno un error [5]. Los resultados esperados los decido yo.
- **Privacidad:** no uso incidencias reales ni datos personales. Tampoco paso contraseñas ni claves a las herramientas.
- **Costes y dependencia:** la demo funciona sin conexión a ningún servicio de IA. Las herramientas solo intervienen en el desarrollo.

### 4.3. Uso previsto en cada fase

| Fase | Herramienta | Tarea |
|---|---|---|
| Planificación | Claude Code | Leer el enunciado, proponer el alcance y dividir el trabajo en pasos |
| Código | Claude Code | Preparar los scripts de entrenamiento y predicción |
| Depuración | Claude Code y Copilot | Explicar errores de la terminal y proponer correcciones |
| Pruebas | GitHub Copilot | Proponer pruebas con pytest, que después reviso |
| Documentación | Claude Code | Preparar borradores del README |

### 4.4. Fuentes

Consultadas el 22/12/2026.

1. [Claude Code: overview](https://code.claude.com/docs/en/overview)
2. [Claude Code: data usage](https://code.claude.com/docs/en/data-usage)
3. [GitHub Copilot: plans](https://docs.github.com/en/copilot/get-started/plans)
4. [GitHub: updates to Copilot interaction data usage policy](https://github.blog/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/)
5. [VS Code: test existing code with AI](https://code.visualstudio.com/docs/agents/guides/test-with-copilot)

## 5. Algoritmo y entrenamiento

- **Paradigma:** aprendizaje supervisado (clasificación).
- **Algoritmo previsto:** TF-IDF para convertir el texto en números y regresión logística para clasificar.

_Pendiente (paso 3): datos, división, validación y resultados._

## 6. Bitácora de uso de IA

| Fecha | Tarea o prompt | Qué hizo la IA | Problemas detectados | Decisión mía |
|---|---|---|---|---|
| 22/12/2026 | Pasé a Claude el enunciado y los apuntes de la unidad | Propuso el clasificador de incidencias y tres formas de trabajar | Avisó de que los datos serían inventados y eso limita la evaluación | Trabajar de forma guiada: la IA prepara el código y yo lo ejecuto, ajusto y subo |

## 7. Verificación

_Pendiente (paso 4): pruebas y capturas._
