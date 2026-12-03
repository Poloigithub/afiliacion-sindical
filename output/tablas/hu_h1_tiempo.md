# hu_h1_tiempo.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

H1: afiliación sindical y huelga en cada año con ronda de la ESS.

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).
- **Afiliación:** ESS, asalariados ocupados de 16 a 64 años (U1), peso `pspwght`, con IC 95 %. En 2012 la ESS no recogió la afiliación en España.

| Columna | Contenido |
|---|---|
| `ronda`, `anio`, `modo`, `n` | Ronda de la ESS, año, modo de entrevista y casos |
| `afiliacion_ess`, `ic_inf`, `ic_sup` | % de afiliados e IC 95 % |
| `huelgas`, `part_ordinarias`, `jorn_ordinarias` | Estadística de conflictos: huelgas, participantes y jornadas en huelgas ordinarias (total − generales). Desde 2017 excluye las huelgas de sector estatales |
| `ss_part_por_100_ordinarias`, `ss_jorn_por_1000_ordinarias` | Seguridad Social: participantes por 100 y jornadas por 1.000 afiliados por cuenta ajena en huelgas ordinarias (desde 2012) |
