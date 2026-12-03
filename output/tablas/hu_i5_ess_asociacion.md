# hu_i5_ess_asociacion.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md#h4-en-las-personas-el-carné-sindical-no-el-asociacionismo)

Participación en asociaciones por sexo en la ESS, 2002-2023.

- **Script:** `src/cruce_huelgas/individual.py`.
- **Fuente:** ESS rondas 1-11, España, peso `pspwght`.
- **Variables:**
  - Rondas 1-9: `wrkorg`, «Ha trabajado en otra organización o asociación en los últimos 12 meses».
  - Rondas 10-11: `volunfp`, «Ha hecho voluntariado para una organización sin ánimo de lucro». Es otra pregunta: las dos series no son comparables.
  - 1 = sí, 2 = no; el resto se excluye.

| Columna | Contenido |
|---|---|
| `ronda`, `anio`, `variable`, `universo`, `sexo` | Ronda, año, variable usada, población (residentes de 16 y más; asalariados ocupados de 16-64) y sexo |
| `n`, `pct_asociacion`, `ic_inf`, `ic_sup` | Casos, % que responde sí e IC 95 % |
| `p_dif_sexo` | p-valor de la diferencia entre mujeres y hombres en esa ronda y universo |
| `afiliacion_sindical` | % de afiliados sindicales en el mismo grupo (la ESS no la recogió en España en 2012) |
