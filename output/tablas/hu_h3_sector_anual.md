# hu_h3_sector_anual.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

H3 año a año: % de mujeres observado entre los huelguistas frente al esperado según el gran sector y según la actividad (16 grupos) de quienes paran.

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).
- **Esperado por actividad:** % de mujeres de cada grupo de actividad entre los asalariados (ESS, rondas 7-11, 2014-2023, `pspwght`), ponderado por los participantes de ese grupo (Seguridad Social, participantes por división CNAE, desde 2019).
- Incluye las huelgas generales, que el cruce por sector no permite separar.

| Columna | Contenido |
|---|---|
| `pct_mujeres_huelga` | % de mujeres entre los participantes (todas las huelgas) |
| `esperado_por_sector`, `diferencia` | Esperado según el gran sector y diferencia en puntos |
| `esperado_por_actividad`, `diferencia_actividad` | Esperado según la actividad y diferencia en puntos |
| `pct_servicios_en_huelga` | % de los participantes que son de servicios |
| `pct_huelga_general` | % de los participantes que lo son en huelgas generales |
