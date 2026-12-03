# hu_i2_modelos.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md#h4-en-las-personas-el-carné-sindical-no-el-asociacionismo)

Regresiones logísticas de haber hecho huelga (alguna vez: `huelga_alguna`; últimos 12 meses: `huelga_12m`). Asalariados de 18 a 64 años con todas las variables válidas.

- **Script:** `src/cruce_huelgas/individual.py`.
- **Fuente:** CIS 3490 (diciembre de 2024, telefónico; serie B), peso `PESO`. IC 95 % de Wilson con n efectivo de Kish.
- **Estimación:** GLM binomial con el peso normalizado a media 1 y errores robustos (HC1).
- **Modelos:**
  - M1: afiliación (referencia: nunca afiliado) y sexo.
  - M2: M1 más grupo de edad, estudios y ocupación (CNO-11 en 3 grupos).
  - M3: M2 más número de asociaciones no sindicales (ninguna / una / dos o más).
  - M4: M3 más la interacción afiliación × mujer.

| Columna | Contenido |
|---|---|
| `y`, `modelo`, `n` | Variable dependiente, especificación y casos |
| `termino` | Coeficiente |
| `odds_ratio`, `or_inf`, `or_sup`, `p` | Razón de odds, IC 95 % y p-valor |
| `efecto_afiliado_pp_total`, `_mujeres`, `_hombres` | Diferencia media de probabilidad, en puntos, entre «afiliado ahora» y «nunca afiliado» (predicciones del modelo promediadas con el peso; es la misma en todas las filas del modelo) |
