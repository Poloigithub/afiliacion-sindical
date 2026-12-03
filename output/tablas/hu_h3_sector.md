# hu_h3_sector.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

H3: mujeres en la huelga, en el empleo y en la afiliación sindical por gran sector. Años con poca huelga general (menos del 10 % de participantes): 2021, 2022 y 2024.

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).
- **ESS** (rondas 9-11, 2018-2023, peso `pspwght`): % de mujeres entre los asalariados y afiliación por sexo en cada sector, a partir de `nacer2` (industria 05-39, construcción 41-43, servicios 45-99; sin agrario).
- **Huelga:** Seguridad Social, participantes por sexo y gran sector. Este cruce incluye las huelgas generales.

| Columna | Contenido |
|---|---|
| `gran_sector` | Sector, total observado o «esperado solo por el sector» (% de mujeres que habría si en cada sector pararan en la misma proporción en que trabajan) |
| `total`, `mujeres`, `pct_mujeres_huelga`, `peso_en_la_huelga` | Participantes, mujeres participantes, % de mujeres y % del sector en la huelga |
| `n_ess`, `n_mujeres` | Asalariados y asalariadas en la ESS |
| `pct_mujeres_asalariados` | % de mujeres entre los asalariados del sector (ESS) |
| `afiliacion_mujeres`, `afiliacion_hombres`, `pct_mujeres_afiliados_sind` | Afiliación sindical por sexo y % de mujeres entre los afiliados del sector (ESS) |
