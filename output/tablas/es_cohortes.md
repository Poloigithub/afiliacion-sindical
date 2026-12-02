# es_cohortes.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Tasa de afiliación por generación (año de nacimiento) y ronda, para separar el efecto de la edad del de la generación.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.

| Columna | Contenido |
|---|---|
| `cohorte` | Año de nacimiento (= año de la ronda − edad) agrupado: antes de 1950, 1950-1964, 1965-1979, 1980-1994, 1995 o después |
| `ronda`, `anio` | Ronda y año |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
| `edad_media` | Edad media ponderada de la generación en esa ronda (eje horizontal del gráfico de la web) |
