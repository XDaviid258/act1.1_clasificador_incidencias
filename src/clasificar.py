"""Clasifica una incidencia escrita en la terminal."""

import sys
from pathlib import Path

import joblib

RUTA_MODELO = Path(__file__).resolve().parent.parent / "modelo" / "clasificador.joblib"


def clasificar(modelo, texto):
    """Devuelve las categorías con su probabilidad, de mayor a menor."""
    probabilidades = modelo.predict_proba([texto])[0]
    return sorted(zip(modelo.classes_, probabilidades), key=lambda par: par[1], reverse=True)


def main():
    if not RUTA_MODELO.exists():
        sys.exit("Falta el modelo. Ejecuta antes: uv run src/entrenar.py")

    texto = " ".join(sys.argv[1:]).strip() or input("Describe la incidencia: ").strip()
    if not texto:
        sys.exit("No has escrito ninguna incidencia.")

    resultados = clasificar(joblib.load(RUTA_MODELO), texto)
    print(f"Categoría: {resultados[0][0]}")
    for categoria, probabilidad in resultados:
        print(f"  {categoria:<20}{probabilidad:.0%}")


if __name__ == "__main__":
    main()
