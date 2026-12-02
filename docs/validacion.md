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
| Tipología: obrera tradicional | 51 % (fila «Medias»: 50 %) | Sí (p. 46, tabla 5) | — | — | Pendiente (paso 5) |
| Tipología: media funcionarial | 27 % | Sí (p. 46, tabla 5) | — | — | Pendiente (paso 5) |
| Tipología: «clase baja de servicios» | 20 % | Sí (p. 46, tabla 5) | — | — | Pendiente (paso 5) |
| Tipología: precariado | 3 % | Sí (p. 46, tabla 5) | — | — | Pendiente (paso 5) |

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
