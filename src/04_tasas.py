"""Tasas de afiliación ponderadas por grupo.

Propósito: calcular tasas ponderadas con IC 95 % y n sin ponderar por edad, sexo, estudios, contrato, jornada, sector, ocupación y ronda; validarlas frente a Funcas y la ESS publicada.
Entradas: data/interim/*.parquet
Salidas: output/tablas/tasas_*.csv (+ .md), output/graficos/tasas_*.png
Paso del pipeline: 3–4 (tasas y validación)

Estado: pendiente. Se implementará tras explorar los codebooks y validar
con el usuario los nombres reales de las variables (paso 1 del plan).
"""
from comun import *  # noqa: F401,F403


def main() -> None:
    raise NotImplementedError("Pendiente: falta explorar los microdatos (paso 1).")


if __name__ == "__main__":
    main()
