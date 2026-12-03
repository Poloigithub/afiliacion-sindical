# hu_i3_asociacionismo.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md#h4-en-las-personas-el-carné-sindical-no-el-asociacionismo)

Pertenencia actual a 11 tipos de asociación, por sexo.

- **Script:** `src/cruce_huelgas/individual.py`.
- **Fuente:** CIS 3490 (diciembre de 2024, telefónico; serie B), peso `PESO`. IC 95 % de Wilson con n efectivo de Kish.
- **Variables:** `ASOCIACIONES_1` a `_11`. Pertenece = 1 (participa activamente) o 2 (no participa). «Alguna asociación no sindical» exige respuesta válida en las 10.
- **Universos:** residentes de 18 y más años, y asalariados de 18 a 64.

| Columna | Contenido |
|---|---|
| `universo`, `asociacion` | Población y tipo de asociación |
| `n_*`, `pct_*`, `ic_inf_*`, `ic_sup_*` | Casos, % ponderado e IC 95 % de mujeres y de hombres (en la última fila de cada universo, `pct_*` es el número medio de asociaciones no sindicales) |
| `diferencia_m_h`, `p` | Mujeres − hombres, en puntos, y p-valor de la diferencia (logit ponderado, HC1) |
