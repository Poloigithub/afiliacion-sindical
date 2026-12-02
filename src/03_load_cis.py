"""Carga del CIS 3490 «Participación política» (diciembre de 2024).

Propósito: leer 3490.sav, recodificar ASOCIACIONES_2 (sindicato), SITLAB, RELALAB, EDAD, SEXO, OCU y CCAA, y conservar PESO y PESOCCAA.
Entradas: data/raw/cis/3490/3490.sav
Salidas: data/interim/cis3490.parquet
Paso del pipeline: 1 (carga CIS)

Estado: pendiente. Variables verificadas en el fichero (ver docs/variables.md);
la estimación provisional está en src/exploracion/cv_cis3490_provisional.py.
"""
from comun import *  # noqa: F401,F403


def main() -> None:
    raise NotImplementedError("Pendiente: falta explorar los microdatos (paso 1).")


if __name__ == "__main__":
    main()
