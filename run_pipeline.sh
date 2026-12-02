#!/usr/bin/env bash
# Ejecuta el pipeline en orden. Uso: ./run_pipeline.sh
# Solo incluye los pasos implementados. 02 (ISSP) está bloqueado por las condiciones de
# GESIS (docs/decisiones.md).
set -euo pipefail
cd "$(dirname "$0")/src"
PY=../.venv/bin/python

echo "== 00_comprobar_datos (informativo: no detiene el pipeline si falta el ISSP)"
"$PY" 00_comprobar_datos.py || true

for s in 01_load_ess 03_load_cis 04_tasas 05_tipologia 06_cv 07_espana_detalle 08_europa 09_cis_politica 10_web; do
  echo "== $s"; "$PY" "$s.py"
done
