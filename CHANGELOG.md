# Changelog

[← README](README.md)

## 2026-12-07

### Web: tarjeta para compartir y sin la sección de tipología
- Etiquetas Open Graph y de X (`summary_large_image`), URL canónica y una descripción nueva.
- `src/11_miniatura.py` genera `web/miniatura.png` (1200 × 630): titular, «1 de cada 6» y la serie de la ESS (U1, `pspwght`).
- Se quita de la web la sección 14 (tipos de afiliados según Martín Artiles), a petición del usuario. La tipología sigue en el informe y en las tablas `tipologia_*`.

## 2026-12-03

### Cruce con las huelgas
- `src/cruce_huelgas/cruce.py` y `graficos.py`: cinco hipótesis sobre afiliación sindical, mujeres y huelga con las series de `huelgas-2026`.
- `src/cruce_huelgas/individual.py`: H4 persona a persona con el CIS 3490 (afiliación, otras asociaciones y huelga por sexo) y participación asociativa por sexo en la ESS 2002-2023. Tablas `hu_i1` a `hu_i5` y gráficos `hu_individual.png` y `hu_asociacion_sexo.png`.
- Informe [output/huelgas_afiliacion.md](output/huelgas_afiliacion.md), siete tablas `hu_*.csv` (+ `.md`) y cuatro gráficos `hu_*.png`.

### Web: serie CIS
- Nueva sección «2. El CIS de 2013 a 2025»: tasa por estudio (series A1 y A2 en color, estudios B como puntos vacíos y sin unir), tasas por grupo de las series agrupadas y tabla de perfil. Las secciones siguientes se renumeran (3 a 14) y se corrigen las referencias cruzadas.
- `src/10_web.py`: bloques `cis_serie`, `cis_grupos` y `cis_perfil`. `web/graficos.js`: el gráfico de puntos admite color por punto y punto vacío.
- Introducción y metodología de la web actualizadas con la serie CIS.

### Serie CIS, pasos 2 a 4: tasas, perfil y gráficos
- `src/cis_serie/02_tasas.py`: validación frente a lo publicado (16 cifras, diferencia máxima 0,05 puntos) y tasas de afiliación actual y alguna vez por estudio, universo, Comunitat Valenciana y grupo. Series A y estudios B en tablas separadas.
- `src/cis_serie/03_perfil.py`: composición de los afiliados frente a los asalariados.
- `src/cis_serie/04_graficos.py`: `cis_serie_tasas.png` y `cis_serie_grupos.png`.
- Siete tablas nuevas con su `.md`; secciones en `docs/metodologia.md`, `docs/fuentes.md`, `docs/validacion.md`, `README.md` (descarga y ejecución) y `output/informe.md` (5 ter). `run_pipeline.sh` ejecuta la serie.

### Serie CIS, paso 0: inventario
- Descargados los microdatos de los estudios CIS 3005, 3135, 3195, 3436, 3462 y 3506 (no se versionan).
- `src/cis_serie/00_inventario.py`: inventario de pregunta, universo, modo, n, peso y variables por estudio, y reproducción de los marginales publicados (desviación 0,0 en los 6).
- Tablas `cis_serie_inventario.csv` y `cis_serie_reproduccion.csv` (+ `.md`). Entradas en `docs/validacion.md` y `docs/decisiones.md`.

### Serie CIS, paso 1: armonización
- Clasificación validada: A1 (3005, 3195), A2 (3462, 3506), B (3135, 3490), C (3436).
- `src/cis_serie/01_armonizar.py` crea `data/interim/cis_serie.parquet` con afiliación actual y alguna vez, edad, estudios, ocupación, situación, contrato, sector, jornada y CCAA. Correspondencias en `docs/variables.md`.

## 2026-12-02

### Tasas por periodo en la web
- `src/04_tasas.py` y `src/07_espana_detalle.py`: tasas por grupo también por periodo (2002-2010, 2014-2018, 2020-2023).
- Web: selectores de periodo en las secciones 3, 5 y 7, con 2020-2023 por defecto. Textos actualizados con las cifras de 2020-2023 (sin brecha de sexo, pendiente de clase suave, contrato a igualdad de edad).
- `src/10_web.py`: marca de versión en los enlaces a scripts y estilos.

### Perfil del afiliado y correcciones
- `src/07_espana_detalle.py`: función `perfil` y tabla `es_perfil.csv` (+ `.md`): composición de los afiliados por periodo y ronda frente a todos los asalariados.
- Web: nueva sección «4. Perfil», con el retrato del afiliado medio, la composición por característica y tres rasgos por ronda. Las secciones siguientes se renumeran.
- Corregida la lectura de género: desde 2008 las tasas de hombres y mujeres son parecidas, y la ventaja femenina de 2023 está dentro del margen de error. Los gráficos de barras por sexo se rotulan como agregado 2002-2023.
- Corregida la nota sobre el CIS 3436: existe («Tendencias de asociacionismo en España»).

### Pasos 7-10: análisis ampliado y web
- `src/07_espana_detalle.py`: desafiliación, género y edad, generaciones, envejecimiento, tamaño del centro, clase (Oesch) y renta, actitudes, voto y modelo logístico. Ocho tablas `es_*.csv`.
- `src/08_europa.py`: tasas por país y ronda, ranking 2023, mediana europea y brechas por país. Tablas `eu_*.csv` y gráfico `eu_ranking_2023.png`.
- `src/09_cis_politica.py`: participación activa, motivos para pertenecer y para dejarlo, voto 2023, ideología y clase subjetiva (`cis_politica.csv`).
- `src/01_load_ess.py`: añade `voto_participo` y `voto_bloque` (2019 y 2023). `src/03_load_cis.py`: añade motivos, voto, ideología, clase subjetiva y fin de mes. `src/comun.py`: `clase_oesch`.
- `src/10_web.py` y `web/`: web estática con 12 secciones y metodología, publicada con GitHub Pages.
- Documentación de cada tabla nueva y de la metodología (clase de Oesch, modelo, Europa, CIS, web).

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
- Presentación-resumen exportada en PDF (copia local en `output/`, no versionada).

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
