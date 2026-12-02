# eu_ranking_2023.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Ranking de países por tasa de afiliación en la ronda 11 (2023-2024).

- **Script:** `src/08_europa.py`. Mismo universo y peso que [eu_pais_ronda](eu_pais_ronda.md).

| Columna | Contenido |
|---|---|
| `puesto` | Posición (1 = más afiliación) |
| `cntry`, `pais`, `ronda`, `anio` | País y ronda |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
