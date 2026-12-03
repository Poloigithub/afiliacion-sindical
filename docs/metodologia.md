# Metodología

[← README](../README.md) · [Variables](variables.md) · [Validación](validacion.md) · [Decisiones](decisiones.md)

*Actualizado el 2026-12-01. Lo marcado como **provisional** está aplicado en los scripts de `src/exploracion/`, pero aún no se ha cerrado como criterio del pipeline.*

## Universo

| Fuente | Definición (provisional) | Motivo |
|---|---|---|
| ESS | Trabajo remunerado en los últimos 7 días (`pdwrk` = 1), asalariado (`emplrel` = 1) y edad 16–64 (`agea`) | Es el «asalariados de 16 a 64» del planteamiento. `emplrel` se refiere al empleo actual *o al último*, así que hace falta `pdwrk` para quedarse con los ocupados |
| CIS 3490 | Trabaja (`SITLAB` = 1), asalariado (`RELALAB` = 1) y edad 18–64 | La muestra del CIS empieza a los 18 años |
| ISSP | No aplicado | Bloqueado (ver [decisiones](decisiones.md)) |

**Universos implementados en el paso 4** (`src/04_tasas.py`):
- **U1, asalariados ocupados de 16 a 64 años:** el universo del planteamiento.
- **U2, asalariados actuales o pasados de 16 años o más** (`emplrel` = 1): la mejor aproximación a las tasas publicadas por Martín Artiles (ver [validacion.md](validacion.md#universo-de-martín-artiles-hipótesis)).

**Pendiente:** comprobar qué universo usa Funcas. Puede ser toda la población, los ocupados, los asalariados con otra franja de edad o los afiliados para la tipología. Hay que ajustar la réplica a cada estudio y documentar la diferencia.

## Afiliación

- **ESS**: afiliado = `mbtru` = 1 («Yes, currently»). Los antiguos afiliados (2) cuentan como no afiliados.
- **CIS 3490**: afiliado = `ASOCIACIONES_2` ∈ {1, 2}, es decir, pertenece, participe o no.

## Ponderación

- **ESS**: `pspwght`, el peso de post-estratificación que incluye el de diseño. Es el peso recomendado por ESS ERIC para estimaciones de un solo país. `pweight` es constante dentro de cada país y ronda, así que no cambia las tasas de España. Al agregar rondas con `pspwght`, cada ronda pesa según su tamaño muestral y no según la población de cada año.
- **CIS 3490**: `PESO` para el total de España y `PESOCCAA` para la Comunitat Valenciana, como indica la ficha técnica. `PESO` ajusta por estudios y reduce mucho el n efectivo: 456 sobre 1.276 asalariados.

## Tasas e intervalos

- Tasa = media ponderada del indicador de afiliado, excluidos los perdidos.
- **IC 95 %**: intervalo de Wilson calculado con el **n efectivo de Kish**, n_ef = (Σw)² / Σw². Tiene en cuenta la pérdida de precisión por la variación de los pesos, pero **no** el efecto del diseño muestral (conglomerados y estratos). La ESS publica variables de diseño (`psu`, `stratum`) desde ciertas rondas; se valorará usarlas.
- Cada celda lleva el **n sin ponderar** y se marca **n < 100** cuando procede.
- **Jornada parcial**: `wkhtot` < 30 horas. `wkhtot` incluye las horas extra, así que puede clasificar como jornada completa a quien tiene un contrato a tiempo parcial con horas extra.

## Comunitat Valenciana

- **ESS**: se agregan las rondas 3–11, sin la 6 (no tiene afiliación para España). Las rondas 1–2 no tienen variable regional. La Comunitat Valenciana aporta entre 65 y 91 asalariados por ronda, así que **ninguna ronda sirve por sí sola**. Se presenta el agregado total y por periodos (2006–2010, 2014–2018 y 2020–2023), con aviso en las celdas de menos de 100 casos.
- **CIS 3490**: estimación transversal de diciembre de 2024 con `PESOCCAA` (y `PESO` para España). Son 163 asalariados valencianos: solo da para la tasa global. Los grupos (sexo, edad, estudios) se calculan, pero todos tienen n < 100.
- **Implementación:** `src/03_load_cis.py` carga el CIS y `src/06_cv.py` calcula las tasas ([cv_tasas.csv](../output/tablas/cv_tasas.csv)). Sustituyen a los scripts provisionales de `src/exploracion/`.
- No se combinan las dos fuentes en una sola cifra, porque difieren en pregunta, modo y universo (ver [validacion.md](validacion.md)).

## Tipología (MCA + Ward)

Implementada en `src/05_tipologia.py`.

| | Réplica | Variante |
|---|---|---|
| Casos | Afiliados actuales (`mbtru` = 1) de 16 años o más | Afiliados actuales asalariados (`emplrel` = 1) de 16 a 64 años |
| Variables activas | Tipo de organización, tamaño del establecimiento, deciles de ingresos, percepción de ingresos y estudios (4 categorías): las 5 del artículo | Ocupación (ISCO a 1 dígito agrupada en 5), estudios, sector, contrato, edad y sexo: las del planteamiento |
| Ilustrativas | Sexo, edad | Tamaño, percepción de ingresos |
| n (2002–2020 / 2002–2023) | 1.528 / 1.704 | 1.359 / 1.505 |

**Procedimiento común:**
- **Matriz indicadora** de las variables activas.
- **Perdidos pasivos:** un caso sin dato en una variable no activa ninguna de sus columnas, pero sigue en el análisis. Así lo sugiere la «N filtrada 1532» del artículo, que coincide con los 1.528 afiliados de 2002–2020. Con casos completos quedarían 863.
- **MCA** con `prince` (`engine="scipy"`, SVD exacta). El motor aleatorizado por defecto daba una segunda dimensión ligeramente distinta según el número de componentes, y Ward amplificaba esa diferencia.
- **Ward** (`scipy`) sobre las coordenadas de los individuos en las **2 primeras dimensiones**, como el artículo.
- **Sin ponderar**, como es habitual en el análisis geométrico de datos. Los tamaños de los clústeres se dan también ponderados con `pspwght`; varían menos de 3 puntos.
- **Dos periodos:** rondas 1–10 (réplica, 2002–2020) y 1–11 (actualización, hasta 2023).

### Elección de k

Se prueba k = 3, 4 y 5 ([tipologia_k.csv](../output/tablas/tipologia_k.csv)). **Ningún criterio da un óptimo claro:**

| Réplica | k = 3 | k = 4 | k = 5 |
|---|---|---|---|
| Silueta 2002–2020 | 0,389 | 0,365 | 0,390 |
| Silueta 2002–2023 | 0,446 | 0,412 | 0,377 |
| Calinski-Harabasz 2002–2020 | 1.197 | 1.315 | 1.329 |

**Se elige k = 4** por tres razones:
1. Es el número del artículo, así que permite comparar clase a clase.
2. Las cuatro clases son interpretables y ninguna baja del 10 %.
3. En 2002–2023 separa las cuatro clases que describe Martín Artiles.

Las soluciones k = 3 y k = 5 se guardan igualmente. Con k = 3 en 2002–2023, la clase trabajadora tradicional reúne el 50,6 %, casi el 51 % publicado, pero la clase baja de servicios desaparece. Con k = 5 aparece una «clase media de pequeña empresa» (9 %).

### Nombre de los clústeres

Los números de Ward son arbitrarios. En la réplica, el nombre se asigna con reglas explícitas que traducen la descripción del artículo (p. 48), aplicadas por este orden sobre los % de casos válidos del clúster:

| Regla | Nombre |
|---|---|
| Universitarios ≥ 50 % y AAPP + sanidad/educación ≥ 40 % | Clase media funcionarial |
| Universitarios ≥ 50 % | Clase media de pequeña empresa |
| Autónomos ≥ 40 % | Precariado |
| < 10 empleados ≥ 30 % e ingresos «difíciles» o «muy difíciles» ≥ 25 % | Clase baja de servicios (con «y precariado» si además autónomos ≥ 20 %) |
| Universitarios ≥ 25 % o ingresos «confortables» ≥ 30 % | Clase intermedia |
| Resto | Clase trabajadora tradicional |

En la variante, el nombre son las dos categorías más sobrerrepresentadas del clúster (al menos el 40 % del clúster y mayor proporción que en el total).

### Lo que hace Martín Artiles (2023), según el artículo

- **Casos:** afiliados, con «N filtrada 1532» sobre un «N total 15.207» (tabla 5). El gráfico 4 da N = 14.099. Incluye autónomos y parados, así que no se limita a los asalariados.
- **Variables activas (5):**
  1. tipo de organización: AAPP, sanidad y educación, empresa pública, empresa privada, autónomo (`tporgwk`, solo desde 2008);
  2. tamaño del establecimiento (`estsz`);
  3. ingresos del hogar en deciles (`hinctnta`, solo desde 2008);
  4. percepción subjetiva de los ingresos (`hincfel`);
  5. nivel de estudios en 4 categorías (primarios, secundarios, FP, universitarios).
- **Variables ilustrativas:** sexo, edad, autoposicionamiento izquierda-derecha, igualitarismo, voto, satisfacción con la democracia y religiosidad.
- **Dimensiones:** retiene 2 («varianza explicada 81 %»). La dimensión 1 la discrimina sobre todo el nivel de estudios y la 2 la percepción de ingresos (tabla 4).
- **Clústeres:** Ward con **4** grupos (clase trabajadora tradicional 51 %, media funcionarial 27 %, clase baja de servicios 20 %, precariado 3 %). El artículo no explica el criterio para elegir 4.
- **Aún no sabemos:** el peso que usa, cómo agrega las rondas 2002–2006 (no tienen `tporgwk` ni deciles de ingresos) y qué hace con 2012.

**Diferencia con el planteamiento del proyecto.** El plan proponía como variables activas clase u ocupación, estudios, sector, contrato, edad y sexo. Martín Artiles deja la edad y el sexo como ilustrativas, no usa ni contrato ni ocupación ISCO, y sí usa el tamaño de empresa y los ingresos. Una réplica fiel tiene que usar sus cinco variables. La versión del plan sería una variante propia.

**Problemas conocidos para la réplica:**
- España no tiene `mbtru` en 2012.
- 2020 es autocumplimentado.
- La ocupación pasa de ISCO-88 a ISCO-08.

## Análisis de detalle para España (paso 7)

`src/07_espana_detalle.py`, sobre asalariados ocupados de 16 a 64 años (U1) con `pspwght`:

- **Desafiliación:** % de afiliados actuales, antiguos y nunca afiliados por ronda (`mbtru` 1/2/3).
- **Género y edad:** tasas por sexo, edad y sus cruces con ronda, sector, contrato, jornada y clase. Peso de las mujeres entre los afiliados frente a su peso entre los asalariados: si coinciden, mujeres y hombres se afilian igual.
- **Generaciones:** la cohorte es el año de la ronda menos la edad, agrupado en 5 tramos. Se sigue a cada cohorte a lo largo de las rondas según su edad media. Si las curvas de distintas cohortes se superponen, la diferencia entre jóvenes y mayores es de edad (ciclo vital), no de generación. Solo se muestran puntos con 50 casos o más.
- **Envejecimiento:** edad media, % de 50 años o más, % de mujeres, del sector público y de universitarios entre los afiliados de cada ronda.
- **Modelo multivariante:** regresión logística (statsmodels, GLM binomial) de `afiliado` sobre sexo, grupo de edad, estudios, contrato, jornada, sector, tamaño del centro y efectos fijos de ronda.
  - **Muestra:** rondas 4–11 sin la 6, porque el sector existe desde 2008; n = 5.271 casos completos.
  - **Pesos y errores:** `pspwght` normalizado a media 1 como peso de frecuencia y errores robustos HC1.
  - **Salidas:** odds ratios con IC 95 %, y **tasas ajustadas**: la probabilidad media predicha si todos los casos tuvieran la categoría, con el resto de características igual (efecto marginal medio). Comparar la tasa observada con la ajustada separa el efecto propio de un grupo del efecto de su composición.
- **Perfil:** composición de los afiliados (de cada 100, cuántos tienen cada característica) por periodo y por ronda, comparada con la de todos los asalariados del mismo periodo. Responde a «cómo es el afiliado», no a «quién se afilia más».
- **Voto:** participación en las últimas generales (`vote`, entre quienes podían votar) en todas las rondas, y bloque votado en las generales de 2019 y 2023 (rondas 10 y 11) para la población de 16 años o más. La armonización de partidos está en [variables.md](variables.md).

### Clase social: esquema de Oesch

La ESS no trae una variable de clase. `comun.clase_oesch` la construye para los asalariados a partir de la ocupación (ISCO-88 en las rondas 1–5 e ISCO-08 en las 6–11), siguiendo la lógica del esquema de Oesch (2006):

- **Lógica de trabajo (horizontal):**

| Lógica | ISCO-08 | ISCO-88 (cuando difiere) |
|---|---|---|
| Técnica | 21, 25, 31, 35 | 21, 31 |
| Organizativa | 1, 24, 33 | 1, 241 y 341–344 |
| Sociocultural | 22, 23, 26, 32, 34 | 22, 23, 32, 33, resto de 24 y de 34 |
| Administrativa | 4 | |
| Servicios | 5, 91, 94, 95, 96 | 5, 91 |
| Producción | 6, 7, 8, 92, 93 | |

- **Nivel de cualificación (vertical):** servicio alto (ISCO 1–2), servicio bajo (ISCO 3), trabajadores cualificados (ISCO 4–8) y no cualificados (ISCO 9).
- **Simplificaciones:** las fuerzas armadas (ISCO 0) quedan sin clase. Es una simplificación del esquema de 16 clases, que distingue además autónomos y empleadores y usa el nivel de cualificación de cada ocupación concreta. Para asalariados ocupados, las dos dimensiones recogen lo esencial.

### Periodos

Las tasas por grupo se dan agregadas (2002–2023) y por **periodo**: 2002–2010 (rondas 1–5), 2014–2018 (rondas 7–9) y 2020–2023 (rondas 10–11). El agregado mezcla dos décadas y oculta cambios. Por ejemplo, en 2002–2023 los hombres salen por delante (17,8 % frente a 15,7 %), cuando en 2020–2023 las tasas son iguales (18,3 % y 18,8 %). Por eso la web muestra por defecto el periodo más reciente, con botones para los anteriores. No se usa la ronda de 2023 sola porque tiene unos 130 afiliados y casi todos los grupos quedarían por debajo de 100 casos.

## Comparación europea (paso 8)

`src/08_europa.py` carga los ficheros integrados con todos los países (en la ronda 10, el cara a cara y el autocumplimentado) y aplica el mismo universo U1 con `pspwght`, que se usa dentro de cada país.

- **Ranking:** tasas por país y ronda; ranking de 2023 (ronda 11, 30 países).
- **Mediana europea:** se calcula sobre los países presentes en cada ronda, sin ponderar por población: cada país pesa igual y la composición cambia entre rondas (21 a 31 países).
- **Brechas por país:** para 2018–2023 (rondas 9–11, países con al menos dos rondas) se calculan cinco diferencias en puntos:
  - mujeres − hombres;
  - 16–34 − 50–64 años;
  - público − privado;
  - temporal − indefinido;
  - no cualificados − directivos y profesionales.

  Se guarda el n del grupo más pequeño de cada brecha.
- **Agrupación descriptiva:** países con sistema de Gante (DK, SE, FI, IS, BE: los sindicatos gestionan el seguro de desempleo), mediterráneos y resto.

## CIS 3490: participación, motivos y política (paso 9)

`src/09_cis_politica.py` analiza lo que solo tiene el CIS:
- **Participación activa:** `ASOCIACIONES_2` = 1 frente a 2.
- **Motivos:** el principal para pertenecer (`ASOCIAPARTI_2`), el de haber pertenecido (`ASOCIAPASADO_2`) y el de haberlo dejado (`ASOCIANOPAR_2`).
- **Política:** recuerdo de voto en las generales de 2023 agrupado en bloques, participación, ideología (1–10) y dificultad para llegar a fin de mes, según la situación de afiliación.
- **Clase subjetiva:** tasa de afiliación según la clase con la que se identifica cada persona.

**Universos:** asalariados de 18 a 64 años, salvo los motivos, que usan a toda la población de 18 años o más (439 afiliados y 483 antiguos afiliados). En la Comunitat Valenciana solo se publica la participación activa, marcada como n < 100.

## Serie CIS

Scripts en `src/cis_serie/` (`00_inventario.py` a `04_graficos.py`). Tablas `cis_serie_*.csv`.

**Estudios y series** (clasificación validada por el usuario el 2026-12-03). Solo se unen en una serie los estudios con la misma pregunta, el mismo modo y el mismo universo:

| Serie | Estudios | Pregunta | Modo | Universo muestral |
|---|---|---|---|---|
| **A1** | 3005 (nov. 2013), 3195 (nov. 2017) | Batería de asociaciones: pertenece y participa / pertenece sin participar / perteneció en los últimos 12 meses / en un pasado más lejano / nunca | Presencial en domicilio | Nacionalidad española, 18+ |
| **A2** | 3462 (may.-jul. 2024), 3506 (mar.-may. 2025) | «¿Está usted afiliado/a en la actualidad a alguna organización sindical, o lo ha estado en el pasado?» | Autoadministrado (internet 78 %, papel 22 %) | Residentes, 18+ |
| **B** (aparte) | 3135 (abr.-jun. 2016) | La pregunta de A2 | Presencial | Residentes, 18+ |
| **B** (aparte) | 3490 (dic. 2024) | Batería con una sola categoría de «pasado» | Telefónico (CATI) | Residentes, 18+ |
| **C** (fuera) | 3436 (ene. 2024) | Mención espontánea de «Sindicatos» entre las asociaciones a las que pertenece o perteneció | Telefónico (CATI) | Residentes, 18+ |

**Medidas.** Afiliación actual (en A1 y 3490, «pertenece», participe o no) y afiliación alguna vez (actual o pasada). N.C. queda fuera del denominador.

**Universo principal:** personas que trabajan, asalariadas, de 18 a 64 años. En los barómetros la situación profesional se pregunta también a parados y jubilados por su último empleo; por eso se exige además «trabaja». Las personas en prácticas o becarias no cuentan. Universo de referencia: toda la población de 18 años y más.

**Ponderación:** la de la ficha técnica de cada estudio (ver la tabla de [variables](variables.md#serie-cis-cis_serieparquet)). 3005 y 3195 no tienen peso. En 3462 y 3506 se usa `PESOFIN`, que corrige además por sexo, edad y estudios.

**Intervalos:** IC 95 % de Wilson con n efectivo de Kish, igual que en la ESS. Aviso `n<100` en toda celda con menos de 100 casos.

**Agrupación.** Dentro de cada serie A los dos estudios se agrupan para las tasas por grupo y el perfil, con sus pesos tal cual (todos tienen media 1). No se agrupa nunca entre series ni con los estudios B.

**Comunitat Valenciana:** solo con 100 o más asalariados de 18 a 64 en la comunidad, lo que deja 3462 en A2 (101 válidos), 3490 en B y 3436 en C. Peso `PESOCCAA` donde existe; en 3462, `PESOFIN`.

**En la web** (sección 2) los estudios se dibujan como puntos con su intervalo, sin líneas que los unan: color por serie y punto vacío para los estudios B.

**Validación:** antes de calcular, `02_tasas.py` reproduce los marginales publicados por el CIS y se detiene si alguno se desvía más de 0,5 puntos ([validacion.md](validacion.md#serie-cis)).

## Cruce con las huelgas

Scripts `src/cruce_huelgas/cruce.py` y `graficos.py`, fuera de `run_pipeline.sh` porque necesitan una copia local del repositorio [huelgas-2026](https://github.com/Poloigithub/huelgas-2026) (por defecto en `../evolucion huelgas/huelgas-2026`; si no, se pasa la ruta como argumento). Resultados en [output/huelgas_afiliacion.md](../output/huelgas_afiliacion.md).

- **Hipótesis fijadas antes de calcular** (docstring del script) y contrastadas todas.
- **Unidades:** años (H1), años y sectores (H2, H3), 15 grupos de actividad (H4) y 17 comunidades (H5). Son correlaciones agregadas, no individuales.
- **Afiliación:** ESS U1 con `pspwght`; actividad desde `nacer2` (rondas 7-11) con los grupos de `huelgas-2026`; comunidad desde `nuts2`. CIS A2 (`PESOFIN`) para el % de mujeres entre afiliados en 2024-2025.
- **Huelga:** series ya calculadas en `huelgas-2026`, sin recalcular: conflictos 1982-2025 (huelgas ordinarias) y Seguridad Social 2018-2026 (por sexo, ámbito, sector, actividad y comunidad; tasas por 1.000 afiliados por cuenta ajena).
- **Contrafactual de H3:** % de mujeres esperado entre los huelguistas = media del % de mujeres de cada sector o actividad (ESS) ponderada por los participantes en huelga de ese sector o actividad.
- **Pruebas:** Spearman con p-valor por permutación (9.999); parciales con los residuos de los rangos.
- **H4 en las personas** (`individual.py`):
  - **CIS 3490**, peso `PESO`, asalariados de 18 a 64 años. Huelga según `ACTI_10`, afiliación según `ASOCIACIONES_2` y otras asociaciones según `ASOCIACIONES_1` y `_3` a `_11`.
  - **Modelos:** logit ponderado (peso normalizado) con errores HC1. Los efectos se dan como diferencias medias de probabilidad.
  - **ESS:** `wrkorg` (rondas 1-9) y `volunfp` (rondas 10-11), por separado.

## Web (paso 10)

`src/10_web.py` reúne en `web/datos.js` las cifras de las tablas de `output/tablas/`, sin recalcular nada. `web/index.html`, `web/graficos.js` (gráficos SVG propios, sin dependencias) y `web/app.js` las dibujan.
- **Gráficos:** paleta categórica validada para modo claro y oscuro; los grupos con n < 100 se pintan en color claro y con asterisco; tooltips con IC y n en cada elemento.
- **Publicación:** se publica con GitHub Pages desde la carpeta `web/` (flujo `.github/workflows/pages.yml`).

## Diferencias con los estudios originales

| Estudio | Diferencia | Por qué |
|---|---|---|
| Funcas (ISSP 2022–2024) | No se replica por ahora | Las condiciones de GESIS prohíben procesar los datos con IA |
| Martín Artiles (ESS 2002–2020) | Universo de las tasas no explicitado. La hipótesis es asalariados actuales o pasados (ver [validacion.md](validacion.md#universo-de-martín-artiles-hipótesis)) | El artículo solo dice «personas de más de 16 años» |
| Martín Artiles: tipología | Se estiman dos versiones: la réplica con las 5 variables del artículo y una variante con las del planteamiento. La réplica no reproduce el reparto publicado (ver [validacion.md](validacion.md)) | Variables, codificación de estudios, tratamiento de perdidos y peso del artículo no están documentados del todo |
