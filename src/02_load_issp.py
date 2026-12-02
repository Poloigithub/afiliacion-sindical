"""Carga y armonización del ISSP.

Propósito: leer los módulos ISSP (incl. ZA8797 Work Orientations I–IV y 2022–2024), filtrar España y armonizar.
Entradas: data/raw/issp/*
Salidas: data/interim/issp_es.parquet
Paso del pipeline: 1 (carga ISSP)

Estado: BLOQUEADO. Las condiciones de uso de GESIS (04-02-2026, §4) prohíben procesar
sus datos con sistemas de IA. Ver docs/decisiones.md antes de tocar este script.
"""
from comun import *  # noqa: F401,F403


def main() -> None:
    raise NotImplementedError("Pendiente: falta explorar los microdatos (paso 1).")


if __name__ == "__main__":
    main()
