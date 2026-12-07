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
| CIS 3490 | Descargado y verificado. El 3436 del planteamiento inicial es un estudio de asociacionismo sin una medida de afiliación actual (ver decisiones) |
| Pipeline `src/01`–`10` | Todos los pasos implementados salvo `02` (ISSP, bloqueado). `src/exploracion/` guarda los scripts provisionales previos |
| Web | <https://poloigithub.github.io/afiliacion-sindical/> (carpeta `web/`, GitHub Pages) |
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

### CIS: serie de afiliación (3005, 3135, 3195, 3436, 3462, 3506)

1. En el Catálogo de estudios del CIS (<https://www.cis.es/es/estudios/catalogo>), busca cada estudio por su número.
2. En su ficha, pulsa **Fichero datos**, rellena el formulario (correo obligatorio, objeto de la solicitud y aceptación de condiciones) y descarga `MD<código>.zip`.
3. Déjalo en `data/raw/cis/<código>/` y descomprímelo en `data/raw/cis/<código>/datos/`:

```bash
cd data/raw/cis && for c in 3005 3135 3195 3436 3462 3506; do unzip -oq $c/MD$c.zip -d $c/datos; done
```

### ISSP (GESIS)

**No se usa por ahora.** Las condiciones de uso de GESIS (versión del 04-02-2026, §4) prohíben procesar sus datos con sistemas de IA, y este proyecto se ha desarrollado con Claude. Los estudios identificados son ZA8797, ZA10000 y ZA10020; el detalle está en [docs/fuentes.md](docs/fuentes.md) y [docs/decisiones.md](docs/decisiones.md).

### Comprobación

Para ver qué microdatos encuentra el pipeline:

```bash
.venv/bin/python src/00_comprobar_datos.py
```

## Ejecución

Pipeline completo, en orden. `run_pipeline.sh` ejecuta todos los pasos menos el `02` (ISSP, bloqueado): `00` (informativo), de `01` a `10` y la serie CIS (`src/cis_serie/`).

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
| `src/07_espana_detalle.py` | España: género y edad, generaciones, clase y renta, voto, modelo | `output/tablas/es_*.csv` |
| `src/08_europa.py` | Comparación europea | `output/tablas/eu_*.csv`, `output/graficos/eu_ranking_2023.png` |
| `src/09_cis_politica.py` | CIS: participación, motivos y voto | `output/tablas/cis_politica.csv` |
| `src/10_web.py` | Datos de la web | `web/datos.js` |
| `src/11_miniatura.py` | Imagen para compartir la web | `web/miniatura.png` |
| `src/cis_serie/00_inventario.py` | Serie CIS: inventario | `output/tablas/cis_serie_inventario.csv`, `cis_serie_reproduccion.csv` |
| `src/cis_serie/01_armonizar.py` | Serie CIS: armonización | `data/interim/cis_serie.parquet` |
| `src/cis_serie/02_tasas.py` | Serie CIS: validación y tasas | `output/tablas/cis_serie_validacion.csv`, `cis_serie_tasas*.csv`, `cis_serie_grupos*.csv` |
| `src/cis_serie/03_perfil.py` | Serie CIS: perfil del afiliado | `output/tablas/cis_serie_perfil*.csv` |
| `src/cis_serie/04_graficos.py` | Serie CIS: gráficos | `output/graficos/cis_serie_*.png` |

Cruce con el repositorio de huelgas (fuera del pipeline: necesita una copia local de [huelgas-2026](https://github.com/Poloigithub/huelgas-2026)):

```bash
.venv/bin/python -I src/cruce_huelgas/cruce.py "../evolucion huelgas/huelgas-2026" && .venv/bin/python -I src/cruce_huelgas/individual.py && .venv/bin/python -I src/cruce_huelgas/graficos.py
```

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

## Web

La web (`web/index.html`) presenta los resultados en 13 secciones con gráficos interactivos y la metodología. La imagen para compartir en redes (`web/miniatura.png`, 1200 × 630) la genera `src/11_miniatura.py`. Es estática: los datos están en `web/datos.js`, que genera `src/10_web.py` a partir de las tablas. Para verla en local:

```bash
.venv/bin/python -m http.server 8765 --directory web
```

Después se abre <http://localhost:8765>. Cada push a `main` la publica en GitHub Pages con el flujo `.github/workflows/pages.yml`.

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
