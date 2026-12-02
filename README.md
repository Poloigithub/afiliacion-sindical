# Perfil de la afiliación sindical en España

Réplica y actualización de dos análisis sobre quién está afiliado a un sindicato en España, más una estimación para la Comunitat Valenciana:

1. **Funcas**, *Focus on Spanish Society* (febrero de 2026): tasa de afiliación por edad (25–44 / 45–64) y jornada (completa / parcial) con datos ISSP 2022–2024. **Bloqueado** de momento: ver [Estado](#estado).
2. **Martín Artiles (2023)**, «¿Representan los sindicatos a la clase trabajadora?», *Sociología del Trabajo* 102: tipología de afiliados por clase social con la ESS 2002–2020 (análisis de correspondencias múltiples + clúster de Ward). Se amplía con la ronda 11 (2023/24).
3. **Comunitat Valenciana**: con la ESS agregando rondas y con el CIS 3490 «Participación política» (diciembre de 2024), ponderado con `PESOCCAA`.

## Estado

*Actualizado el 2026-12-01.*

| Pieza | Estado |
|---|---|
| ESS rondas 1–11 | Descargadas e inventariadas. Hay dos huecos para España: ESS6 sin afiliación y ESS10 solo en el fichero autocumplimentado. Ver [docs/variables.md](docs/variables.md) |
| ISSP (GESIS) | **No descargado.** Las condiciones de uso de GESIS prohíben procesar sus datos con IA. Ver [docs/decisiones.md](docs/decisiones.md) |
| CIS 3490 | Descargado y verificado. El «CIS 3436» del planteamiento inicial no existía como tal (ver decisiones) |
| Pipeline `src/01`–`06` | `01` (carga ESS), `04` (tasas) y `05` (tipología) implementados; `02`, `03` y `06` son esqueletos. Estimaciones provisionales en `src/exploracion/` |
| Validación frente a lo publicado | Pendiente. Antes hay que comprobar las cifras de referencia en las publicaciones originales ([docs/validacion.md](docs/validacion.md)) |

## Instalación

Hace falta [uv](https://docs.astral.sh/uv/), que descarga Python 3.11 por sí mismo si no está instalado. Desde la raíz del proyecto:

```bash
uv venv --python 3.11 .venv
```

```bash
uv pip install --python .venv/bin/python -r requirements.txt
```

`requirements.txt` fija versiones mínimas. `requirements.lock` guarda las versiones exactas con las que se ha ejecutado el proyecto. Para reproducirlo al pie de la letra:

```bash
uv pip install --python .venv/bin/python -r requirements.lock
```

## Datos

Los microdatos **no se incluyen en el repositorio**: `.gitignore` excluye todo `data/raw/` y `data/interim/`. Cada persona debe descargarlos de la fuente oficial y dejarlos en la carpeta indicada. Las fichas completas están en [docs/fuentes.md](docs/fuentes.md).

### ESS (European Social Survey)

1. Entra en el ESS Data Portal, <https://ess.sikt.no/>, e inicia sesión (registro gratuito, también con cuenta de Google).
2. En *The European Social Survey (ESS)* → *Browse by round*, abre cada ronda → *Browse files and documentation* → *ESSn – integrated file* → botón **SPSS**.
3. Para la ronda 10, descarga **además** *ESS10 Self-completion – integrated file, edition 3.2*. España solo está en ese fichero.
4. Deja los `.zip` tal cual en `data/raw/ess/` y descomprime los `.sav` en `data/raw/ess/sav/`:

```bash
cd data/raw/ess && for z in ESS*.zip; do unzip -oq "$z" '*.sav' -d sav/; done
```

Ediciones usadas (las sumas SHA-256 están en `data/raw/ess/SHA256SUMS` de la copia local):

| Fichero | Ronda | Edición |
|---|---|---|
| `ESS1e06_7.zip` | 1 (2002) | 6.7 |
| `ESS2e03_6.zip` | 2 (2004) | 3.6 |
| `ESS3e03_7.zip` | 3 (2006) | 3.7 |
| `ESS4e04_6.zip` | 4 (2008) | 4.6 |
| `ESS5e03_6.zip` | 5 (2010) | 3.6 |
| `ESS6e02_7.zip` | 6 (2012) | 2.7 |
| `ESS7e02_3.zip` | 7 (2014) | 2.3 |
| `ESS8e02_3.zip` | 8 (2016) | 2.3 |
| `ESS9e03_3.zip` | 9 (2018) | 3.3 |
| `ESS10e03_3.zip` | 10 (2020), cara a cara | 3.3 (España no está) |
| `ESS10SCe03_2.zip` | 10 (2020), autocumplimentado | 3.2 (incluye España) |
| `ESS11e04_2.zip` | 11 (2023) | 4.2 |

### CIS 3490 «Participación política»

1. Abre el Catálogo de estudios del CIS: <https://www.cis.es/es/estudios/catalogo>. La ficha del estudio está en <https://www.cis.es/es/estudios/participacion-politica>.
2. Pulsa **Fichero datos**, rellena el formulario «Datos del solicitante» (solo el correo es obligatorio) y descarga `MD3490.zip`.
3. Déjalo en `data/raw/cis/` y descomprímelo en `data/raw/cis/3490/`:

```bash
cd data/raw/cis && unzip -oq MD3490.zip -d 3490
```

### ISSP (GESIS)

**No se usa por ahora.** Las condiciones de uso de GESIS (versión del 04-02-2026, §4) prohíben procesar sus datos con sistemas de IA, y este proyecto se ha desarrollado con Claude. Los estudios identificados son ZA8797, ZA10000 y ZA10020; el detalle está en [docs/fuentes.md](docs/fuentes.md) y [docs/decisiones.md](docs/decisiones.md).

### Comprobación

Para ver qué microdatos encuentra el pipeline:

```bash
.venv/bin/python src/00_comprobar_datos.py
```

## Ejecución

Pipeline completo, en orden. Por ahora `run_pipeline.sh` ejecuta solo los pasos implementados: `00` (informativo), `01`, `04` y `05`. `02` está bloqueado; `03`, `05` y `06` se irán añadiendo.

```bash
./run_pipeline.sh
```

| Script | Paso | Salida |
|---|---|---|
| `src/00_comprobar_datos.py` | Inventario de microdatos | Pantalla |
| `src/01_load_ess.py` | Carga y armonización ESS | `data/interim/ess_es.parquet` |
| `src/02_load_issp.py` | Carga ISSP (bloqueado) | `data/interim/issp_es.parquet` |
| `src/03_load_cis.py` | Carga CIS 3490 | `data/interim/cis3490.parquet` |
| `src/04_tasas.py` | Tasas ponderadas y validación | `output/tablas/tasas_*.csv`, `output/graficos/` |
| `src/05_tipologia.py` | MCA + Ward (Martín Artiles) | `output/tablas/tipologia_*.csv`, `output/graficos/` |
| `src/06_cv.py` | Comunitat Valenciana | `output/tablas/cv_*.csv` |

Scripts de exploración (fuera del pipeline, sirven para reproducir las cifras provisionales de la documentación):

```bash
.venv/bin/python -I src/exploracion/inventario_ess.py data/raw/ess/sav inventario_ess.json
```

```bash
.venv/bin/python -I src/exploracion/cv_ess_provisional.py data/raw/ess/sav
```

```bash
.venv/bin/python -I src/exploracion/cv_cis3490_provisional.py data/raw/cis/3490/3490.sav
```

## Estructura

```
data/raw/{ess,issp,cis}/   microdatos originales (no versionados)
data/interim/              ficheros armonizados (no versionados)
docs/                      documentación metodológica
docs/referencias/          PDF de las publicaciones de referencia (no versionados)
src/                       scripts del pipeline (00–06) y funciones comunes
src/exploracion/           scripts de exploración previos al pipeline
output/tablas/             CSV de resultados, cada uno con su .md descriptivo
output/graficos/           PNG
```

## Documentación

- [docs/fuentes.md](docs/fuentes.md): ficha de cada fuente (organismo, rondas, n de España, universo, ponderación, condiciones de uso, cita).
- [docs/variables.md](docs/variables.md): diccionario de variables por fuente y ronda, con recodificaciones y rupturas de serie.
- [docs/metodologia.md](docs/metodologia.md): universo, tasas e intervalos, MCA y Ward, y diferencias con los estudios originales.
- [docs/validacion.md](docs/validacion.md): cifras publicadas frente a las obtenidas.
- [docs/decisiones.md](docs/decisiones.md): registro fechado de decisiones y consultas.
- [CHANGELOG.md](CHANGELOG.md): cambios por commit.
- [output/informe.md](output/informe.md): informe de resultados (en construcción).
