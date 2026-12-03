# hu_i1_huelga_afiliacion.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md#h4-en-las-personas-el-carné-sindical-no-el-asociacionismo)

Participación en huelgas según afiliación sindical y sexo. Asalariados de 18 a 64 años.

- **Script:** `src/cruce_huelgas/individual.py`.
- **Fuente:** CIS 3490 (diciembre de 2024, telefónico; serie B), peso `PESO`. IC 95 % de Wilson con n efectivo de Kish.
- **Huelga:** `ACTI_10` «Participar en una huelga». Alguna vez = 1 (últimos 12 meses) o 2 (antes); nunca la haría = 4. N.S./N.C. excluidos.
- **Afiliación:** `ASOCIACIONES_2`. Ahora = 1-2, antes = 3, nunca = 4.

| Columna | Contenido |
|---|---|
| `medida` | Ha hecho huelga alguna vez / en los últimos 12 meses / nunca la haría |
| `sexo`, `afiliacion3` | Grupo («Total» = todos) |
| `n`, `n_si` | Casos y casos que responden sí, sin ponderar |
| `pct`, `ic_inf`, `ic_sup` | % ponderado e IC 95 % |
| `aviso` | n < 100 |
