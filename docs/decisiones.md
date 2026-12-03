# Registro de decisiones

[← README](../README.md) · [Metodología](metodologia.md) · [Validación](validacion.md)

Formato: fecha · qué se decide · por qué · alternativas descartadas. Las consultas al usuario se marcan con **[consulta]**.

---

### 2026-12-03 · Cruce con el repositorio de huelgas **[consulta]**

- **Qué:** el usuario pidió hipótesis y comprobación sobre afiliación, mujeres y huelga, usando su repositorio `huelgas-2026` (copia local, al día con GitHub).
- **Dónde:** el código vive en este repositorio (`src/cruce_huelgas/`) y lee las series del otro sin modificarlas. No entra en `run_pipeline.sh` porque depende de una ruta externa.
- **Huelgas ordinarias y generales por separado** cuando la fuente lo permite (ámbito por sexo), porque las generales del 8M de 2018 y 2019 tienen un 72-79 % de mujeres y sesgarían cualquier comparación. En el cruce por sector no se pueden separar: se usan años con menos del 10 % de huelga general y se avisa.
- **Actividad en la ESS:** se lee `nacer2` de los ficheros originales (rondas 7-11), porque no estaba en `ess_es.parquet`.
- **Lectura de H1:** la correlación negativa no se interpreta como causal: coincide con el cambio de 2017 en la estadística de conflictos.
- **H4 en las personas con el CIS 3490.** Es el único estudio del proyecto que pregunta a la vez por afiliación, otras asociaciones y participación en huelgas. Es de la serie B: sus resultados van aparte y no se comparan con niveles de la serie A.
- **Asociacionismo de las mujeres:** el usuario lo planteó como hipótesis y se contrasta con dos fuentes. Las variables de la ESS cambian en 2020 (`wrkorg` → `volunfp`), así que las dos series se dibujan separadas y no se unen.

### 2026-12-03 · Serie CIS, pasos 2 a 4: tasas, perfil y gráficos

- **Series A agrupadas:** para las tasas por grupo y el perfil se juntan los dos estudios de cada serie A (A1: 3005+3195; A2: 3462+3506). Comparten pregunta, modo y universo, y así casi todas las celdas pasan de 100 casos. Las tasas por estudio se publican también.
- **Estudios B** en tablas propias (`*_b.csv`) y como puntos huecos sin línea en el gráfico. **A1 y A2 no se unen** con una línea.
- **Comunitat Valenciana** solo donde hay 100 o más asalariados de 18 a 64: 3462, 3490 y 3436.
- **N.C.** fuera del denominador en las tasas, dentro en la validación, que reproduce cómo publica el CIS.
- **Lectura:** el salto de A1 (15 %) a A2 (19-23 %) no se interpreta como una subida, porque cambian pregunta, modo, universo y periodo a la vez.

### 2026-12-03 · Serie CIS, paso 0: inventario **[consulta]**

- **Qué:** `src/cis_serie/00_inventario.py` documenta los estudios 3005, 3135, 3195, 3436, 3462 y 3506 (y 3490 como candidato) y reproduce sus marginales publicados. Tablas `cis_serie_inventario.csv` y `cis_serie_reproduccion.csv`.
- **Reproducción:** las 7 cifras publicadas salen exactas (desviación 0,0 puntos) con el peso de cada ficha técnica: ninguno en 3005 y 3195, `PESO2` en 3135, `PESO` en 3436 y 3490, `PESOFIN` en 3462 y 3506.
- **Problemas de comparabilidad encontrados:** (1) 3005 y 3195 solo entrevistan a personas de nacionalidad española; (2) la pregunta directa se hizo en presencial (3135) y en autoadministrada por internet o papel (3462, 3506); (3) 3436 no separa afiliación actual de pasada y la recoge como mención espontánea.
- **Validado:** el usuario aceptó la clasificación A1 (3005, 3195), A2 (3462, 3506), B (3135, 3490) y C (3436) el mismo día.
- **Armonización (paso 1):** las personas en prácticas o becarias no cuentan como asalariadas ocupadas, porque los barómetros no tienen esa categoría. Ocupación a 4 grupos para que las celdas no queden demasiado pequeñas. Jornada con el corte de 30 horas, como en la ESS.

### 2026-12-01 · Entorno: uv y Python 3.11

- **Qué:** entorno virtual `.venv` con uv y CPython 3.11.15. `requirements.txt` con versiones mínimas y `requirements.lock` con las exactas.
- **Por qué:** el Python del sistema era el 3.9.6 y el proyecto pide 3.11 o superior. uv ya estaba instalado.
- **Descartado:** `venv` con el Python del sistema (versión insuficiente).

### 2026-12-01 · Los microdatos no se versionan

- **Qué:** `.gitignore` excluye `data/raw/**` y `data/interim/**`. Solo se versionan los `.gitkeep`. Se guardan sumas SHA-256 en local para dejar constancia de la edición usada.
- **Por qué:** las licencias de ESS (CC BY-NC-SA, que recomienda no redistribuir y enlazar al portal), CIS y GESIS. Además, el tamaño (más de 500 MB de `.sav`).

### 2026-12-01 · Descarga de los datos por Claude desde el navegador de la app **[consulta]**

- **Qué:** el usuario inicia sesión en cada portal y Claude localiza los ficheros. Antes de cada descarga, Claude pide permiso indicando nombre, origen y tamaño.
- **Por qué:** los portales exigen cuenta. Claude no crea cuentas, no escribe contraseñas ni rellena formularios con datos personales.

### 2026-12-01 · ESS: ficheros integrados por ronda en SPSS

- **Qué:** se usan los 11 ficheros integrados (todos los países), más el autocumplimentado de la ronda 10.
- **Por qué:** garantizan todas las variables propias de cada ronda (`iscoco`/`isco08`, `regioaes`/`region`, pesos) y el SPSS conserva las etiquetas.
- **Descartado:** el *Datafile builder* solo con España (más ligero, pero sin garantía de que incluya todas las variables de cada ronda).

### 2026-12-01 · ESS10: se usa el fichero autocumplimentado **[consulta]**

- **Qué:** se descarga `ESS10SCe03_2` (Self-completion, ed. 3.2).
- **Por qué:** España tiene 0 casos en el fichero cara a cara `ESS10e03_3`. Está en el autocumplimentado (2.283 casos).
- **Consecuencia:** ruptura de modo en 2020 (ver [variables.md](variables.md#rupturas-de-serie-ess)).

### 2026-12-01 · ESS6 (2012): hueco de afiliación

- **Qué:** la ronda 6 se excluye de todo cálculo de afiliación para España.
- **Por qué:** `mbtru` está vacía en los 1.889 casos españoles (comprobado también con los perdidos de usuario). El resto de países sí la tienen.
- **Pendiente:** buscar la explicación en la documentación nacional de la ESS6.

### 2026-12-01 · ISSP: no se descarga de GESIS **[consulta]**

- **Qué:** no se aceptan las condiciones de GESIS ni se descargan ZA8797, ZA10000 ni ZA10020.
- **Por qué:** las GESIS Data Usage Terms (vigentes desde el 04-02-2026), §4, dicen: «The use of AI systems for processing the database provided to the user by GESIS is prohibited». Hay excepciones caso por caso a petición del usuario. El usuario ofreció asumir la responsabilidad, pero Claude no procesa datos cuyas condiciones lo prohíben expresamente, porque el sistema de IA que los procesaría sería él mismo.
- **Alternativas abiertas:**
  1. Pedir la excepción a GESIS (redacción del correo pendiente).
  2. Buscar los ficheros ISSP españoles que distribuye el CIS y revisar sus condiciones.
  3. Que el usuario ejecute por su cuenta scripts escritos sin ver los datos.

### 2026-12-01 · CIS: se descarta el 3435 y se usa el 3490 **[consulta]** (corregido el 2026-12-02)

- **Corrección (2026-12-02):** la conclusión original de que el 3436 «no existía» era errónea. El **3436 existe**: es «Tendencias de asociacionismo en España» (enero de 2024, CATI, 5.973 entrevistas). Se confirmó con la API de datos.gob.es y su ficha técnica. Lo que no existe es un barómetro 3436: el de enero de 2024 es el 3435. El 3436 mide la pertenencia a sindicatos solo como mención espontánea dentro de «asociaciones a las que pertenece o ha pertenecido», así que no sirve para la afiliación actual (ver la serie del CIS).
- **Qué:** se descarta el barómetro 3435 y se usa el **CIS 3490 «Participación política»** (diciembre de 2024).
- **Por qué:** el número 3436 salió de una conversación anterior con Claude y el usuario no sabe de dónde viene. El barómetro de enero de 2024 es el **3435** y su cuestionario no tiene pregunta de afiliación. El usuario buscó «sindicato» en el catálogo del CIS y localizó el 3490. Este estudio tiene `ASOCIACIONES_2` («Un sindicato»), `SITLAB`, `RELALAB`, `CCAA` y `PESOCCAA` (comprobado en el cuestionario, la ficha técnica y el `.sav`). Sus condiciones (Ley 37/2007) no restringen el uso de IA.
- **Consecuencia:** las demás cifras de referencia del planteamiento inicial se tratan como **no verificadas** (ver [validacion.md](validacion.md)).
- **Pendiente:** revisar otros resultados de la búsqueda (203) por si hay estudios con la misma batería que permitan agregar casos de la Comunitat Valenciana.

### 2026-12-01 · Universo provisional

- **Qué:** ESS: `pdwrk` = 1, `emplrel` = 1 y 16–64 años. CIS: `SITLAB` = 1, `RELALAB` = 1 y 18–64 años.
- **Por qué:** es la definición del planteamiento («asalariados de 16 a 64»). `pdwrk` excluye a quienes no trabajan, porque `emplrel` también se refiere al último empleo.
- **Descartado (de momento):** `mnactic` = 1 (actividad principal: trabajo remunerado), más restrictivo con estudiantes que trabajan. Se revisará al leer los estudios originales.

### 2026-12-01 · Peso e intervalos

- **Qué:** ESS con `pspwght`. CIS con `PESO` para España y `PESOCCAA` para la Comunitat Valenciana. IC de Wilson con n efectivo de Kish.
- **Por qué:** son los pesos que recomienda cada fuente para estimaciones dentro de un país o de una comunidad. Wilson funciona mejor que Wald con proporciones pequeñas y n reducidos.
- **Descartado (de momento):** errores con diseño complejo (PSU y estratos). Pendiente de valorar.

### 2026-12-01 · Artículo de Martín Artiles descargado **[consulta]**

- **Qué:** se descarga el PDF de acceso abierto desde la revista (revistas.ucm.es, DOI 10.5209/stra.85831) a `docs/referencias/martin_artiles_2023_stra85831.pdf`. El `.gitignore` lo deja fuera del repositorio por derechos de autor.
- **Resultado:** las cifras 11,5 % / 14,4 % y 51 / 27 / 20 / 3 % están en el artículo. El universo de las tasas no está explicitado; la mejor aproximación es asalariados actuales o pasados (11,3 % / 15,9 %). Las variables activas del MCA son distintas de las del planteamiento (ver [metodologia.md](metodologia.md#tipología-mca--ward)).
- **Pendiente:** decidir si la tipología replica las variables del artículo, las del planteamiento o las dos.

### 2026-12-01 · Carga de la ESS: sin filtro de universo y con banderas

- **Qué:** `src/01_load_ess.py` guarda a todas las personas entrevistadas en España, más las banderas `ocupado`, `asalariado`, `asalariado_ocupado` y `edad_16_64`.
- **Por qué:** cada estudio replicado usa un universo distinto (tasas del plan, Martín Artiles, tipología sobre afiliados). Así cada paso elige el suyo sin volver a cargar los datos.
- **Comprobación:** con el parquet se reproducen exactamente las cifras provisionales (CV 18,3 %, n = 617; España 17,3 %, n = 6.490; Martín Artiles 11,3 % y 15,9 %).

### 2026-12-01 · Estudios en 4 categorías (Martín Artiles)

- **Qué:** `estudios4`: ES-ISCED I → Primarios; II y IIIa → Secundarios; IIIb y IV → FP; V1 y V2 → Universitarios.
- **Por qué:** el artículo usa «primarios, secundarios, secundarios con FP y universitarios» sin dar la correspondencia. ES-ISCED IIIb (rama inferior de la secundaria superior) y IV (formación profesional avanzada) son, en España, los niveles de FP.
- **Riesgo:** es una suposición. Si la tipología no se reproduce, hay que revisarla en primer lugar.

### 2026-12-01 · Ingresos: deciles solo desde 2008

- **Qué:** `ingresos_decil` solo tiene valores en R4–R11. Los 12 tramos de R1–R3 se guardan aparte (`ingresos_tramo12`) y no se convierten.
- **Por qué:** los tramos de R1–R3 no son deciles nacionales y convertirlos introduciría supuestos. Martín Artiles también presenta sus datos de ingresos para 2008–2020 (gráfico 3).
- **Consecuencia:** una réplica de su MCA con los deciles se limita en la práctica a 2008–2020. `tporgwk` tampoco existe antes de 2008.

### 2026-12-02 · Gráficos por grupo: periodo reciente por defecto **[consulta]**

- **Qué:** las tasas por grupo de la web (secciones 3, 5 y 7) se muestran por periodo, con 2020–2023 por defecto y botones para 2014–2018 y 2002–2010, en lugar del agregado 2002–2023.
- **Por qué:** el usuario señaló que 2002–2023 es demasiado para un gráfico de barras. El agregado contradecía la serie (mujeres por debajo en el agregado, iguales hoy). Una sola ronda (2023) daría celdas demasiado pequeñas.
- **Efecto en las lecturas:**
  - En 2020–2023 desaparece la brecha de sexo.
  - La pendiente por clase es suave (20–22 % frente a 16–17 %).
  - A igualdad de edad, temporales e indefinidos se afilian parecido, mientras que en 2002–2010 la diferencia era grande.
  - Los textos de la web se rehicieron con las cifras de 2020–2023.
- **Técnico:** los enlaces a los scripts llevan una marca de versión (`?v=hash`) que pone `src/10_web.py`, para que el navegador no use datos antiguos.

### 2026-12-02 · Ampliación: género y edad, clase, voto, Europa y web **[consulta]**

- **Qué:** a petición del usuario se añaden cuatro bloques:
  - análisis de detalle para España: desafiliación, género y edad, generaciones, envejecimiento, tamaño, clase y renta, actitudes, voto y modelo logístico (`src/07_espana_detalle.py`);
  - comparación europea con la ESS (`src/08_europa.py`);
  - participación, motivos y voto con el CIS (`src/09_cis_politica.py`);
  - una web estática publicada en GitHub Pages (`src/10_web.py`, `web/`).
- **Clase:** se construye con el esquema de Oesch simplificado en lugar de usar el nivel de estudios o la clase subjetiva, porque es el estándar europeo y se aplica igual a todos los países. La clase subjetiva del CIS se analiza aparte.
- **Generaciones:** se usan 5 cohortes de 15 años y solo los puntos con 50 casos o más. Las cohortes de antes de 1950 y de 1995 en adelante no se dibujan porque solo tienen 2–3 puntos.
- **Modelo:** logit ponderado con errores robustos en lugar de un modelo multinivel. Es suficiente para un solo país y fácil de explicar en la web.
- **Mediana europea sin ponderar:** responde a «cómo es un país europeo típico» y no depende del tamaño de Alemania o Francia.
- **Web:** gráficos SVG propios en lugar de una librería externa, para que la página no dependa de terceros y funcione sin conexión. Firma como «@poloi» y declara el uso de Claude Opus 5.5.
- **Privacidad:** antes del primer push se reescribió la autoría de todos los commits con la identidad «poloi» y la dirección privada de GitHub, y se eliminó del historial el PDF de la presentación. El PDF queda como copia local.

### 2026-12-02 · Pasos 3 y 6: CIS y Comunitat Valenciana en el pipeline

- **Qué:** `src/03_load_cis.py` y `src/06_cv.py` sustituyen a los scripts provisionales de `src/exploracion/`, que se conservan como registro. Reproducen sus cifras exactamente (CV 18,3 % y 25,8 %; España 17,3 % y 23,3 %).
- **Estudios en el CIS:** se usa la variable resumida `ESTUDIOS` (7 categorías) en vez de `NIVELESTENTREV` (16). La correspondencia con las 4 categorías de la ESS es directa salvo «Otros».
- **Celdas pequeñas:** se calculan y publican todas, marcadas con `n<100`, en vez de suprimirlas. El usuario pidió avisar, no ocultar.

### 2026-12-02 · Tipología: dos versiones, perdidos pasivos y k = 4 **[consulta]**

- **Qué:** se estiman la réplica (5 variables del artículo) y la variante (variables del planteamiento), las dos para 2002–2020 y 2002–2023. El usuario aceptó hacer ambas.
- **Perdidos:** tratamiento pasivo, porque el n del artículo (1.532) coincide con el de todos los afiliados (1.528) y no con el de los casos completos (863).
- **k:** se elige 4 por comparabilidad e interpretabilidad. Silueta y Calinski-Harabasz no señalan un óptimo claro. Se guardan k = 3 y k = 5.
- **Nombres:** reglas explícitas, documentadas en [metodologia.md](metodologia.md#nombre-de-los-clústeres), en vez de nombrar a mano. Así el nombre no depende del número arbitrario de Ward y sobrevive a una reejecución.
- **SVD exacta** (`engine="scipy"`): el motor aleatorizado de `prince` cambiaba los clústeres entre ejecuciones.
- **Resultado:** la réplica no reproduce los porcentajes publicados (ver [validacion.md](validacion.md#tipología-de-martín-artiles-la-réplica-no-reproduce-el-reparto)).

### 2026-12-01 · Comunitat Valenciana: dos fuentes por separado

- **Qué:** la ESS (rondas 3–11 sin la 6, agregadas) y el CIS 3490 se presentan por separado, no combinadas.
- **Por qué:** difieren en la pregunta, el modo, el universo y el periodo. La diferencia observada (18,3 % frente a 25,8 %) se documenta en lugar de promediarla.
