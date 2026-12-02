# es_tamano.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Tasa de afiliación por tamaño del establecimiento (`estsz`).

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.

| Columna | Contenido |
|---|---|
| `tamano` | <10, 10-24, 25-99, 100-499, 500+ empleados en el centro de trabajo |
| `ronda`, `periodo` | «Todas» (agregado 2002-2023) o «Por periodo» (2002-2010, 2014-2018, 2020-2023) |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
