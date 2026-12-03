# hu_h4_actividad.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

H4: afiliación sindical, % de mujeres y huelga en 15 grupos de actividad (sin el agrario, que no tiene tasa de huelga).

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).
- **ESS** (rondas 7-11, 2014-2023, peso `pspwght`): asalariados ocupados de 16 a 64 años, actividad según `nacer2` agrupada como en `huelgas-2026`.
- **Huelga:** media de 2019-2025 de las tasas por actividad de la Seguridad Social (ordinarias y generales).

| Columna | Contenido |
|---|---|
| `grupo` | Grupo de actividad |
| `n_ess`, `afiliacion`, `ic_inf`, `ic_sup`, `aviso` | Casos, % de afiliados, IC 95 % (Wilson, n efectivo de Kish) y aviso si n < 100 |
| `pct_mujeres`, `pct_publico` | % de mujeres y % en el sector público entre los asalariados (ESS) |
| `jorn_por_1000`, `part_por_100` | Jornadas de huelga por 1.000 afiliados y participaciones por 100 afiliados a la SS |
