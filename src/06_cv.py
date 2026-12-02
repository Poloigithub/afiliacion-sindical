"""Estimación para la Comunitat Valenciana.

Propósito: tasa de afiliación en la CV con el CIS 3490 (PESOCCAA) y con la ESS agregando las rondas 3-11 sin la 6 (aviso si n < 100).
Entradas: data/interim/cis3490.parquet, data/interim/ess_es.parquet
Salidas: output/tablas/cv_*.csv (+ .md)
Paso del pipeline: 6 (Comunitat Valenciana)

Estado: pendiente. Versiones provisionales en src/exploracion/cv_ess_provisional.py
y src/exploracion/cv_cis3490_provisional.py.
"""
from comun import *  # noqa: F401,F403


def main() -> None:
    raise NotImplementedError("Pendiente: falta explorar los microdatos (paso 1).")


if __name__ == "__main__":
    main()
