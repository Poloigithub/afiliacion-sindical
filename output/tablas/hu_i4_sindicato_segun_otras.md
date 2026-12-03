# hu_i4_sindicato_segun_otras.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md#h4-en-las-personas-el-carné-sindical-no-el-asociacionismo)

Afiliación sindical por sexo según el número de asociaciones no sindicales. Asalariados de 18 a 64 años.

- **Script:** `src/cruce_huelgas/individual.py`.
- **Fuente:** CIS 3490 (diciembre de 2024, telefónico; serie B), peso `PESO`. IC 95 % de Wilson con n efectivo de Kish.

| Columna | Contenido |
|---|---|
| `otras_cat`, `sexo` | Asociaciones no sindicales (ninguna / una / dos o más / total) y sexo |
| `n`, `n_afiliados_sind` | Casos y afiliados, sin ponderar |
| `afiliacion_sindical`, `ic_inf`, `ic_sup` | % de afiliados ahora e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish (bajo por la dispersión de `PESO`) y aviso si n < 100 |
