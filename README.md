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

_Pendiente (paso 1): tabla comparativa y uso en cada fase._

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
