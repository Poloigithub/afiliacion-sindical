# es_envejecimiento.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Perfil de los afiliados por ronda: edad media, % de 50 años o más, % de mujeres, % del sector público y % de universitarios.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.

| Columna | Contenido |
|---|---|
| `ronda`, `anio` | Ronda y año |
| `n_afiliados` | Afiliados en la muestra |
| `edad_media_afiliados`, `edad_media_asalariados` | Edad media ponderada |
| `pct_50_mas_afiliados`, `pct_mujeres_afiliados`, `pct_publico_afiliados`, `pct_universitarios_afiliados` | % ponderados entre los afiliados (sector público solo desde 2008) |
| `peso` | Peso usado |
