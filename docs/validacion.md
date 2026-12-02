# Validación frente a las cifras publicadas

[← README](../README.md) · [Metodología](metodologia.md) · [Decisiones](decisiones.md)

*Actualizado el 2026-12-01.*

> **Aviso.** Las cifras «publicadas» de la tabla vienen del planteamiento inicial del proyecto, que se redactó con ayuda de Claude en otra conversación. Esa misma fuente dio un número de estudio CIS que no existía (ver [decisiones.md](decisiones.md)). Por eso **ninguna se considera verificada** hasta contrastarla con la publicación original. Si tienes los PDF de Funcas y de Martín Artiles, déjalos en `docs/referencias/`.

Umbral de aviso: una desviación de más de **2 puntos**.

| Cifra de referencia | Valor de referencia | ¿Verificado en la fuente? | Obtenido | Diferencia (pp) | Estado |
|---|---|---|---|---|---|
| ISSP 2024: asalariados < 65 afiliados | ~18 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 25–44, jornada completa | 18 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 25–44, jornada parcial | 10 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 45–64, jornada completa | 26 % | No | — | — | Bloqueado (GESIS) |
| ISSP 2022–24: 45–64, jornada parcial | 24 % | No | — | — | Bloqueado (GESIS) |
| ESS 2002 | ~11,5 % | No | *pendiente* | — | Falta fijar el universo de Martín Artiles |
| ESS 2020 | ~14,4 % | No | *pendiente* | — | Ídem. Además, ruptura de modo |
| Tipología: obrera tradicional | ~51 % | No | — | — | Pendiente (paso 5) |
| Tipología: media funcionarial | ~27 % | No | — | — | Pendiente (paso 5) |
| Tipología: servicios media-baja | ~20 % | No | — | — | Pendiente (paso 5) |
| Tipología: precariado | ~3 % | No | — | — | Pendiente (paso 5) |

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
