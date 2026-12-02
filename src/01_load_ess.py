"""Carga y armonización de la ESS (rondas 1–11).

Propósito: leer los ficheros integrados ESS, filtrar España (cntry == ES), armonizar variables entre rondas y aplicar el universo.
Entradas: data/raw/ess/*
Salidas: data/interim/ess_es.parquet
Paso del pipeline: 1 (carga ESS)

Estado: pendiente. Inventario hecho (src/exploracion/inventario_ess.py, docs/variables.md).
Ojo: España en la ronda 10 está en ESS10SCe03_2 (autocumplimentado), no en ESS10e03_3.
"""
from comun import *  # noqa: F401,F403


def main() -> None:
    raise NotImplementedError("Pendiente: falta explorar los microdatos (paso 1).")


if __name__ == "__main__":
    main()
