# Validación frente a las cifras publicadas

[← README](../README.md) · [Metodología](metodologia.md) · [Decisiones](decisiones.md)

*Actualizado el 2026-12-01.*

> **Aviso.** Las cifras de referencia vienen del planteamiento inicial del proyecto, redactado con ayuda de Claude en otra conversación. Esa misma fuente dio un número de estudio CIS que no existía. Las de **Martín Artiles (2023) ya están verificadas** en el artículo (`docs/referencias/martin_artiles_2023_stra85831.pdf`, que no se versiona). Las de **Funcas siguen sin verificar**.

Umbral de aviso: una desviación de más de **2 puntos**.

| Cifra de referencia | Valor de referencia | ¿Verificado en la fuente? | Obtenido | Diferencia (pp) | Estado |
|---|---|---|---|---|---|
| ISSP 2024: asalariados < 65 afiliados | ~18 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 25–44, jornada completa | 18 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 25–44, jornada parcial | 10 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 45–64, jornada completa | 26 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 45–64, jornada parcial | 24 % | No | — | — | Bloqueado (GESIS) |
| ESS 2002 | 11,5 % | Sí (p. 42) | 10,9 % (IC 8,9–13,2) | −0,7 | OK, pero con un universo **hipotético** (U2; ver abajo) |
| ESS 2020 | 14,4 % | Sí (p. 42) | 15,9 % (IC 14,1–18,0) | +1,5 | OK, con el mismo universo hipotético. Ruptura de modo |
| Tipología: obrera tradicional | 51 % (fila «Medias»: 50 %) | Sí (p. 46, tabla 5) | 29,5 % | −21,5 | **AVISO** |
| Tipología: media funcionarial | 27 % | Sí (p. 46, tabla 5) | 20,8 % | −6,2 | **AVISO** |
| Tipología: «clase baja de servicios» | 20 % | Sí (p. 46, tabla 5) | 14,4 % (fusionada con el precariado) | −8,6 frente a 20 + 3 | **AVISO** |
| Tipología: precariado | 3 % | Sí (p. 46, tabla 5) | (fusionado con la anterior) | — | **AVISO** |

## Tipología de Martín Artiles: la réplica no reproduce el reparto

Réplica con k = 4 y 2002–2020 ([tipologia_clusters.csv](../output/tablas/tipologia_clusters.csv), [gráfico](../output/graficos/tipologia_comparacion.png)): media funcionarial 20,8 %, **clase intermedia 35,3 %**, clase baja de servicios y precariado 14,4 % y clase trabajadora tradicional 29,5 %.

**Lo que coincide:**
- Las mismas dimensiones de fondo: la 1 opone estudios universitarios e ingresos altos a estudios primarios e ingresos bajos; la 2 separa a los autónomos y las microempresas.
- Una clase media funcionarial (universitarios, AAPP, sanidad y educación, ingresos confortables) de tamaño parecido (21 % frente a 27 %).
- Un grupo de microempresas e ingresos difíciles.

**Lo que no coincide:**
- Aparece una **clase intermedia** (35 %) que el artículo no tiene: estudios mixtos, ingresos confortables o suficientes, sector público y privado. Si se sumara a la trabajadora tradicional daría el 65 %.
- La clase baja de servicios y el precariado salen **fusionados**.
- En 2002–2023 la media funcionarial crece hasta el 39 % y absorbe a la intermedia. Las cuatro clases del artículo aparecen, pero con otros tamaños (trabajadora 27 %, baja de servicios 24 %, precariado 10 %).
- Medidas de discriminación (tabla 4, [tipologia_discriminacion.csv](../output/tablas/tipologia_discriminacion.csv)): en el artículo la percepción de ingresos domina las dos dimensiones (0,73 y 0,83). Aquí pesan más los estudios y los deciles en la dimensión 1 y la organización en la 2.

**Posibles causas, sin poder distinguirlas:**
1. La codificación de estudios en 4 categorías (supuesta; ver [decisiones](decisiones.md)).
2. El tratamiento de los perdidos: el artículo no lo explica.
3. El procedimiento de SPSS, posiblemente HOMALS o CATPCA, frente a un MCA estándar. Su «81 % de varianza explicada» no es una inercia de MCA.
4. Las ediciones de los ficheros: la ESS revisa sus ediciones y la tabla 1 da n distintos para 2006 y 2020.
5. La regla de corte de Ward.

La comparación es cualitativa: la estructura es parecida, los porcentajes no.

## Universo de Martín Artiles: hipótesis

El artículo dice que el universo «está formado por personas de más de 16 años» (p. 41) y que los datos «han sido ponderados», pero no dice con qué peso ni a qué denominador corresponden el 11,5 % y el 14,4 %. Hemos probado varias opciones con `pspwght` y `mbtru` = 1:

| Universo probado | 2002 (ESS1) | 2020 (ESS10 autocumplimentado) |
|---|---|---|
| Toda la muestra de 16 años o más | 7,5 % | 11,7 % |
| Trabajan (`pdwrk` = 1) | 14,0 % | 18,4 % |
| Asalariados ocupados (`pdwrk` = 1, `emplrel` = 1) | 16,4 % | 20,9 % |
| Asalariados ocupados de 16 a 64 años | 15,3 % | 21,0 % |
| **Asalariados actuales o pasados (`emplrel` = 1, cualquier edad)** | **11,3 %** | **15,9 %** |

La única opción que se acerca en los dos años es la última. En el pipeline (`src/04_tasas.py`, universo U2) se le añade la condición de tener 16 años o más, como dice el artículo. Con ella, 2002 queda en 10,9 %. La comparación automática está en [output/tablas/tasas_validacion.csv](../output/tablas/tasas_validacion.csv). Es una hipótesis, no una réplica exacta: 2020 se desvía 1,5 puntos. La tabla 1 del artículo da para 2020 un n de 2.285 (el fichero actual tiene 2.283) e incluye 2012, aunque `mbtru` está vacía para España en esa ronda.

## Observaciones previas

- **Fechas del ISSP 2024 en España.** Según la ficha de GESIS (ZA10020 v2.0.0, del 16-10-2026), el trabajo de campo en España fue del 26-01-2026 al 01-05-2026. Un informe de febrero de 2026 no pudo usar esos datos. O la cifra de Funcas sale de otra fuente (quizá una publicación previa del CIS), o la referencia no es correcta.
- **ISSP 2023 sin España.** El módulo 2023 (ZA10010) no incluye España en GESIS. Un «2022–2024» para España solo puede salir de 2022 y 2024, o del fichero propio del CIS para 2023 si existe.

## Cifras provisionales propias (sin comparación publicada)

Asalariados ocupados con la ESS (16–64 años, `pspwght`) y asalariados con el CIS 3490 (18–64 años). Las obtienen los scripts de `src/exploracion/`.

| Estimación | n | Tasa | IC 95 % |
|---|---|---|---|
| ESS España, rondas 3–11 sin R6 (agregado) | 6.490 | 17,3 % | 16,3–18,3 |
| ESS Comunitat Valenciana, rondas 3–11 sin R6 | 617 | 18,3 % | 15,4–21,7 |
| CIS 3490 España (`PESO`) | 1.276 | 23,3 % | 19,6–27,4 |
| CIS 3490 Comunitat Valenciana (`PESOCCAA`) | 163 | 25,8 % | 19,4–33,3 |

**El CIS da unos 6–7 puntos más que la ESS.** No se puede separar cuánto pesa cada causa:
- **La pregunta:** el CIS pregunta por «un sindicato» dentro de una batería de asociaciones; la ESS por «trade union or similar».
- **El modo:** el CIS es CATI con cuotas; la ESS es una muestra probabilística cara a cara.
- **El peso:** `PESO` ajusta mucho por estudios.
- **El periodo:** el CIS es una sola foto de diciembre de 2024; la ESS agrega 2006–2023.

## Serie CIS

*Pasos 0 y 3, 2026-12-03.* Marginales publicados por el CIS para la pregunta de afiliación, sobre toda la muestra (N.C. incluido). Se comprueban dos veces: con los ficheros originales (`src/cis_serie/00_inventario.py`, [cis_serie_reproduccion](../output/tablas/cis_serie_reproduccion.md)) y con el fichero armonizado (`src/cis_serie/02_tasas.py`, [cis_serie_validacion](../output/tablas/cis_serie_validacion.md)), que se detiene si algo se desvía. Umbral de parada de la serie: **0,5 puntos**. Las 16 cifras dan OK; la diferencia máxima es de 0,05 puntos.

| Estudio | Publicado | Obtenido | Peso | Diferencia |
|---|---|---|---|---|
| 3005 (2013) | 3,4 / 4,0 / 83,2 (pertenece y participa / pertenece sin participar / nunca), n = 2.472 | 3,4 / 4,0 / 83,2, n = 2.472 | ninguno | 0,0 |
| 3195 (2017) | 2,9 / 4,8 / 83,0, n = 2.482 | 2,9 / 4,8 / 83,0, n = 2.482 | ninguno | 0,0 |
| 3135 (2016) | 7,8 / 13,3 / 78,7 (actual / pasado / nunca) | 7,8 / 13,3 / 78,7 | `PESO2` | 0,0 |
| 3436 (2024) | 6,5 % menciona sindicatos | 6,5 % | `PESO` | 0,0 |
| 3462 (2024) | 12,1 / 15,3 / 70,5 | 12,1 / 15,3 / 70,5 | `PESOFIN` | 0,0 |
| 3506 (2025) | 11,7 / 19,2 / 67,7 | 11,7 / 19,2 / 67,7 | `PESOFIN` | 0,0 |

En 3135 sin ponderar sale 7,9 / 13,2 / 78,7; la publicación usa `PESO2`. En 3462 y 3506, `PESO` (sin la corrección por sexo, edad y estudios) daría 12,8 y 12,5 en lugar de 12,1 y 11,7.

**Coherencia con lo ya calculado:** el 3490 da en la serie CIS lo mismo que en el pipeline principal (`src/06_cv.py`): España 23,3 % y Comunitat Valenciana 25,8 %.

**Comparación orientativa con la ESS** (asalariados ocupados, 16-64 en la ESS y 18-64 en el CIS; no es una validación porque cambian pregunta y modo):

| Año | CIS | ESS |
|---|---|---|
| 2013-2018 | A1 2013: 15,7 %; B 3135 2016: 15,5 %; A1 2017: 15,0 % | 2014: 18,9 %; 2016: 17,1 %; 2018: 18,9 % (cara a cara) |
| 2020-2025 | A2 2024: 23,1 %; B 3490 2024: 23,3 %; A2 2025: 19,5 % | 2020: 21,0 % (autocumplimentado); 2023: 15,8 % (cara a cara) |

Los modos sin entrevistador en persona (autoadministrado, ESS10 autocumplimentado) dan cifras más altas que los presenciales. El 3490, telefónico, también. No se puede separar el cambio real del efecto del modo.
