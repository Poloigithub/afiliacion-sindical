"""Tipología de afiliados (réplica de Martín Artiles, 2023).

Propósito: MCA (prince) sobre los afiliados y clúster de Ward (scipy) con 3–5 grupos; primero rondas 1–10, luego con la 11.
Entradas: data/interim/ess_es.parquet
Salidas: output/tablas/tipologia_*.csv (+ .md), output/graficos/mca_*.png
Paso del pipeline: 5 (tipología)

Estado: pendiente. Se implementará tras explorar los codebooks y validar
con el usuario los nombres reales de las variables (paso 1 del plan).
"""
from comun import *  # noqa: F401,F403


def main() -> None:
    raise NotImplementedError("Pendiente: falta explorar los microdatos (paso 1).")


if __name__ == "__main__":
    main()
