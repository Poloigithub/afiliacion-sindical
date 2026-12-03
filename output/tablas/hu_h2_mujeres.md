# hu_h2_mujeres.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

H2: peso de las mujeres en la huelga, en la afiliación sindical y en el empleo, 2018-2026.

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).
- **Pesos:** ESS `pspwght`; CIS `PESOFIN`. Los datos de huelga y de asalariados son registros, sin peso.

| Columna | Contenido |
|---|---|
| `pct_mujeres_huelga_ordinaria` | % de mujeres entre los afiliados a la SS en huelgas de empresa o de sector |
| `pct_mujeres_huelga_general` | Lo mismo en huelgas generales (2018 y 2019: 8M) |
| `pct_mujeres_asalariados_ss` | % de mujeres entre los afiliados por cuenta ajena a la SS |
| `part_ordinaria_por_100_mujeres`, `..._hombres` | Participaciones en huelgas ordinarias por 100 afiliados de cada sexo |
| `pct_mujeres_afiliados_sind`, `fuente_afiliados_sind` | % de mujeres entre los afiliados sindicales (ESS 2018, 2020 y 2023; CIS 3462 en 2024 y 3506 en 2025) y su fuente |
| `afiliacion_mujeres`, `afiliacion_hombres` | Tasa de afiliación sindical de cada sexo, en % |
| `indice_huelga_vs_empleo` | `pct_mujeres_huelga_ordinaria` ÷ `pct_mujeres_asalariados_ss`; mayor que 1 = sobrerrepresentadas |
