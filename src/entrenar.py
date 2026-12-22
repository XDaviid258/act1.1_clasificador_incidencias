"""Entrena el clasificador de incidencias y lo evalúa con frases no vistas."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline

RAIZ = Path(__file__).resolve().parent.parent
RUTA_ENTRENAMIENTO = RAIZ / "data" / "incidencias.csv"
RUTA_TEST = RAIZ / "data" / "test.csv"
RUTA_MODELO = RAIZ / "modelo" / "clasificador.joblib"


def crear_buscador():
    """Prepara el modelo y las configuraciones que se van a comparar."""
    modelo = Pipeline(
        [
            # Convierte cada frase en números según lo característica que es cada palabra.
            ("tfidf", TfidfVectorizer(strip_accents="unicode")),
            # Aprende qué palabras apuntan a cada categoría.
            ("clasificador", LogisticRegression(max_iter=1000)),
        ]
    )
    # alpha regula el modelo: cuanto más alto, más simple.
    alphas = [0.01, 0.1, 1.0]
    configuraciones = [
        # Palabras sueltas, o palabras sueltas y parejas de palabras.
        {
            "tfidf__analyzer": ["word"],
            "tfidf__ngram_range": [(1, 1), (1, 2)],
            "clasificador__alpha": alphas,
        },
        # Trozos de 3 a 5 letras: "imprime" e "impresora" comparten "impr".
        {
            "tfidf__analyzer": ["char_wb"],
            "tfidf__ngram_range": [(3, 5)],
            "clasificador__alpha": alphas,
        },
    ]
    # 5 pliegues con la misma proporción de categorías en cada uno.
    pliegues = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    return GridSearchCV(modelo, configuraciones, cv=pliegues, scoring="f1_macro")


def main():
    entrenamiento = pd.read_csv(RUTA_ENTRENAMIENTO)
    test = pd.read_csv(RUTA_TEST)
    print(f"Frases de entrenamiento: {len(entrenamiento)}")
    print(f"Frases de test: {len(test)}")

    buscador = crear_buscador()
    buscador.fit(entrenamiento["texto"], entrenamiento["categoria"])
    print(f"\nMejor configuración: {buscador.best_params_}")
    print(f"F1 en validación cruzada: {buscador.best_score_:.2f}")

    # El test solo se usa aquí, con la configuración ya elegida.
    predicciones = buscador.predict(test["texto"])
    print("\nResultados en test:")
    print(classification_report(test["categoria"], predicciones, zero_division=0))

    print("Matriz de confusión (filas: real, columnas: predicción):")
    clases = buscador.classes_
    matriz = confusion_matrix(test["categoria"], predicciones, labels=clases)
    print(pd.DataFrame(matriz, index=clases, columns=clases).to_string())

    print("\nFrases mal clasificadas:")
    for texto, real, prediccion in zip(test["texto"], test["categoria"], predicciones):
        if real != prediccion:
            print(f"- {texto} | real: {real} | predicción: {prediccion}")

    RUTA_MODELO.parent.mkdir(exist_ok=True)
    joblib.dump(buscador.best_estimator_, RUTA_MODELO)
    print(f"\nModelo guardado en {RUTA_MODELO.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
