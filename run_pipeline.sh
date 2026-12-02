#!/usr/bin/env bash
# Ejecuta el pipeline completo, en orden. Uso: ./run_pipeline.sh
set -euo pipefail
cd "$(dirname "$0")/src"
PY=../.venv/bin/python
for s in 00_comprobar_datos 01_load_ess 02_load_issp 03_load_cis 04_tasas 05_tipologia 06_cv; do
  echo "== $s"; "$PY" "$s.py"
done
