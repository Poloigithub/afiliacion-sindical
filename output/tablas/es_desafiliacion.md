# es_desafiliacion.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Situación de afiliación (actual, antes, nunca) por ronda.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), y también toda la población de 16 años o más (columna `universo`).

| Columna | Contenido |
|---|---|
| `universo` | «Asalariados ocupados 16-64» o «Población 16+» |
| `ronda`, `anio` | Ronda ESS y año |
| `situacion` | Actual · Antes · Nunca (`mbtru` 1, 2, 3) |
| `pct` | % ponderado de cada situación (suman 100 por ronda) |
| `n` | Casos sin ponderar con respuesta válida |
| `peso` | Peso usado |
