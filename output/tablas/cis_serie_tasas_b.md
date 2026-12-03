# cis_serie_tasas_b.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md#serie-cis)

Tasas de los **estudios B** (fuera de las series, se publican aparte y marcados) y del dato descriptivo del estudio C.

- **B · 3135** (2016): pregunta directa como la de A2, pero en entrevista presencial (módulo ISSP).
- **B · 3490** (diciembre de 2024): batería de asociaciones como la de A1, pero telefónica y con una sola categoría de «pasado».
- **C · 3436** (enero de 2024): solo «alguna vez», como mención espontánea de «Sindicatos» entre las asociaciones a las que se pertenece o perteneció. Subestima mucho la afiliación y no es comparable con nada.
- **Script:** `src/cis_serie/02_tasas.py`.
- **Pesos:** 3005 y 3195 ninguno (ficha técnica: «Ponderación: no procede»); 3135 `PESO2`; 3490 `PESO` (España) y `PESOCCAA` (Comunitat Valenciana); 3436 `PESO` y `PESOCCAA`; 3462 y 3506 `PESOFIN`.

Mismas columnas que [cis_serie_tasas](cis_serie_tasas.md). La Comunitat Valenciana aparece en 3490 (163 asalariados) y 3436 (310).
