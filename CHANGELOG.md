# Changelog

[← README](README.md)

## 2026-12-01

### Paso 1: carga de la ESS
- `src/01_load_ess.py` implementado: lee las 11 rondas (la 10 autocumplimentada), filtra España, armoniza 42 variables y guarda `data/interim/ess_es.parquet` y `ess_es_resumen.csv`.
- `pyarrow` añadido a `requirements.txt`.
- `docs/variables.md`: tabla de variables armonizadas. `docs/decisiones.md`: carga sin filtro de universo, estudios en 4 categorías y deciles de ingresos solo desde 2008.

### Presentación-resumen
- `output/resumen_presentacion.pdf`: resumen del informe en 10 diapositivas (estado provisional a 1 de diciembre de 2026).

### Martín Artiles (2023): referencia verificada
- PDF del artículo en `docs/referencias/` (no versionado). Cifras de validación de Martín Artiles verificadas, hipótesis sobre su universo (`docs/validacion.md`) y procedimiento real de su MCA + Ward (`docs/metodologia.md`).

### Documentación inicial
- README con instalación, descarga de cada fuente, ejecución y estado del proyecto.
- `docs/fuentes.md`, `docs/variables.md`, `docs/metodologia.md`, `docs/validacion.md` y `docs/decisiones.md`, con lo verificado en los ficheros descargados.
- `output/informe.md` como esqueleto.

### Exploración de datos
- `src/exploracion/inventario_ess.py`: inventario de variables de la ESS por ronda para España.
- `src/exploracion/cv_ess_provisional.py`: tasa provisional de afiliación en la Comunitat Valenciana con la ESS agregada (rondas 3–11 sin la 6).
- `src/exploracion/cv_cis3490_provisional.py`: tasa provisional con el CIS 3490 (España y Comunitat Valenciana).
- Docstrings de `src/01`, `02`, `03` y `06` actualizados con lo encontrado: ESS10 autocumplimentado, bloqueo del ISSP y CIS 3490 en lugar del 3436.

### Esqueleto del proyecto
- Entorno con uv y Python 3.11, `requirements.txt` y `requirements.lock`.
- Estructura `data/`, `src/`, `output/` y `.gitignore`, que excluye los microdatos.
- `src/comun.py` (rutas), `src/00_comprobar_datos.py` (inventario de ficheros) y esqueletos de `src/01`–`06` con docstring.
- `run_pipeline.sh` para ejecutar el pipeline en orden.
