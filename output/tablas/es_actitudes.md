# es_actitudes.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Actitudes medias según la situación de afiliación (actual, antes, nunca) y periodo.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** población de 16 años o más.

| Columna | Contenido |
|---|---|
| `periodo` | 2002-2010, 2014-2018, 2020-2023 |
| `situacion` | Actual · Antes · Nunca |
| `n` | Casos sin ponderar |
| `izquierda_derecha_0_10` | Media de `lrscale` (0 izquierda, 10 derecha) |
| `igualitarismo_1_5` | Media de 6 − `gincdif` (5 = muy de acuerdo con que el gobierno reduzca las diferencias de ingresos) |
| `satisfaccion_democracia_0_10`, `religiosidad_0_10` | Medias de `stfdem` y `rlgdgr` |
| `pct_ingresos_dificiles` | % que vive «con dificultad» o «con mucha dificultad» con los ingresos del hogar |
| `universo`, `peso` | Población y peso |
