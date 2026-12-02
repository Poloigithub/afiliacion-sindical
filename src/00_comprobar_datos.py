"""Comprueba qué microdatos hay en data/raw/.

Propósito: inventario rápido antes de ejecutar el pipeline.
Entradas: data/raw/ess/, data/raw/issp/, data/raw/cis/.
Salidas: listado por pantalla (fichero y tamaño); código de salida 1 si falta alguna fuente.
Paso del pipeline: 0 (previo a la carga).
"""
import sys

from comun import ficheros_fuente

falta = False
for fuente in ("ess", "issp", "cis"):
    ficheros = ficheros_fuente(fuente)
    print(f"[{fuente}] {len(ficheros)} fichero(s)")
    for f in ficheros:
        print(f"   {f.name}  ({f.stat().st_size / 1e6:.1f} MB)")
    falta |= not ficheros
sys.exit(1 if falta else 0)
