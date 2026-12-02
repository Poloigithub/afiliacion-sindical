#!/usr/bin/env bash
# Ejecuta el pipeline en orden. Uso: ./run_pipeline.sh
# Solo incluye los pasos implementados. 02 (ISSP) está bloqueado por las condiciones de
# GESIS (docs/decisiones.md); 03 y 06 se añadirán cuando estén hechos.
set -euo pipefail
cd "$(dirname "$0")/src"
PY=../.venv/bin/python

echo "== 00_comprobar_datos (informativo: no detiene el pipeline si falta el ISSP)"
"$PY" 00_comprobar_datos.py || true

for s in 01_load_ess 04_tasas 05_tipologia; do
  echo "== $s"; "$PY" "$s.py"
done
