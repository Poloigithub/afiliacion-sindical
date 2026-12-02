# Changelog

[← README](README.md)

## 2026-12-02

### Informe y presentación
- `output/informe.md`: secciones 1 (metodología breve) y 6 (diferencias con los estudios originales) y limitaciones ampliadas.
- Presentación-resumen actualizada con las cifras finales (11 diapositivas, una nueva sobre grupos en España).

### Pasos 3 y 6: CIS 3490 y Comunitat Valenciana
- `src/03_load_cis.py`: carga y armoniza el CIS 3490 en `data/interim/cis3490.parquet`.
- `src/06_cv.py`: tasas para la Comunitat Valenciana y España con la ESS (agregada, por periodo, por ronda y por grupo) y con el CIS 3490, con avisos de n < 100. Salidas `output/tablas/cv_tasas.csv` (+ `.md`) y `output/graficos/cv_comparacion.png`. Sección 5 del informe.
- `run_pipeline.sh` ejecuta todos los pasos menos el 02 (bloqueado).

### Paso 5: tipología de afiliados
- `src/05_tipologia.py`: MCA (`prince`, SVD exacta) y Ward (`scipy`) con k = 3, 4 y 5, en dos versiones (réplica de Martín Artiles y variante del planteamiento) y dos periodos (2002–2020 y 2002–2023). Perdidos pasivos y nombres de clúster por reglas explícitas.
- Salidas: `output/tablas/tipologia_{k,clusters,perfiles,discriminacion}.csv` con su `.md`, y `output/graficos/tipologia_{comparacion,mca_replica}.png`.
- La réplica no reproduce el 51/27/20/3 publicado; está documentado en `docs/validacion.md`. Sección 4 del informe.
- `run_pipeline.sh` incluye el paso 05.

## 2026-12-01

### Paso 4: tasas ponderadas
- `src/04_tasas.py`: tasas con IC 95 % (Wilson con n efectivo de Kish) y n sin ponderar, por ronda y por edad, sexo, estudios, contrato, jornada, sector y ocupación, para U1 (asalariados ocupados de 16 a 64 años) y U2 (asalariados actuales o pasados de 16 años o más). Validación automática frente a Martín Artiles, dentro de 2 puntos en 2002 y 2020.
- `src/comun.py`: funciones `tasa_ponderada` y `tabla_tasas`.
- Salidas: `output/tablas/tasas_{ronda,grupo,validacion}.csv` con su `.md`, y `output/graficos/tasas_{ronda,grupo}.png`. Sección 2 del informe.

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
