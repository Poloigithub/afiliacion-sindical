# eu_mediana.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Mediana europea y posición de España por ronda.

- **Script:** `src/08_europa.py`. La mediana se calcula sobre las tasas de los países presentes en cada ronda (cada país pesa igual; la composición cambia).

| Columna | Contenido |
|---|---|
| `ronda`, `anio` | Ronda y año |
| `mediana`, `p25`, `p75` | Mediana y percentiles 25 y 75 de las tasas de los países |
| `n_paises` | Países en la ronda |
| `espana`, `puesto_espana` | Tasa de España y su puesto (1 = más afiliación) |
