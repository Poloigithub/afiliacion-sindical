# hu_h5_territorio.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

H5: afiliación sindical y huelga por comunidad autónoma (sin Ceuta y Melilla).

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).
- **ESS** (rondas 7-11, 2014-2023, peso `pspwght`): región NUTS-2.
- **Huelga:** media de 2019-2025 de las tasas por comunidad de la Seguridad Social (ordinarias y generales).

| Columna | Contenido |
|---|---|
| `ccaa` | Comunidad autónoma |
| `n_ess`, `afiliacion`, `ic_inf`, `ic_sup`, `aviso` | Casos, % de afiliados, IC 95 % y aviso si n < 100 |
| `jorn_por_1000`, `part_por_100` | Jornadas por 1.000 y participaciones por 100 afiliados a la SS |
