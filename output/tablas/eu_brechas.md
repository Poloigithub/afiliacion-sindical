# eu_brechas.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Brechas de afiliación por país en 2018-2023 (rondas 9-11 agregadas).

- **Script:** `src/08_europa.py`. Asalariados ocupados de 16 a 64 años, `pspwght`. Solo países con al menos dos de las tres rondas.

| Columna | Contenido |
|---|---|
| `cntry`, `pais`, `rondas` | País y número de rondas |
| `n`, `tasa` | Casos y tasa total |
| `brecha_mujeres_hombres` | Puntos: tasa de mujeres − tasa de hombres |
| `brecha_jovenes_mayores` | 16-34 − 50-64 años |
| `brecha_publico_privado` | Sector público − privado |
| `brecha_temporal_indefinido` | Temporal − indefinido |
| `brecha_noculificados_serviciosalto` | Trabajadores no cualificados − directivos y profesionales (Oesch) |
| `*_n_min` | Casos del grupo más pequeño de cada brecha (menos de 100 = poco fiable) |
| `grupo` | Gante (DK, SE, FI, IS, BE), Mediterráneo (ES, PT, IT, GR, FR, CY) o Resto |
