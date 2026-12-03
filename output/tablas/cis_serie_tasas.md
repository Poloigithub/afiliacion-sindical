# cis_serie_tasas.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md#serie-cis)

Tasas de afiliación de las **series A** del CIS: A1 (batería de asociaciones, presencial, solo nacionalidad española: 3005 y 3195) y A2 (pregunta directa, autoadministrada por internet o papel: 3462 y 3506). **A1 y A2 no forman una sola serie**: cambian la pregunta y el modo.

- **Script:** `src/cis_serie/02_tasas.py`.
- **Denominador:** casos válidos (N.C. fuera), por eso la tasa sobre la población de 18 años y más difiere en una décima de lo publicado.
- **Pesos:** 3005 y 3195 ninguno (ficha técnica: «Ponderación: no procede»); 3135 `PESO2`; 3490 `PESO` (España) y `PESOCCAA` (Comunitat Valenciana); 3436 `PESO` y `PESOCCAA`; 3462 y 3506 `PESOFIN`.

| Columna | Contenido |
|---|---|
| `serie`, `estudio`, `anio`, `campo` | Serie, código CIS, año y meses de campo |
| `ambito` | España o Comunitat Valenciana. La comunidad solo aparece si tiene 100 o más asalariados de 18 a 64 (aquí, solo 3462) |
| `universo` | «Asalariados 18-64» (principal: trabaja, asalariado, 18 a 64 años) o «Población 18+» (referencia) |
| `medida` | «Actual» (afiliado ahora) o «Alguna vez» (ahora o en el pasado) |
| `n`, `n_afiliados` | Casos válidos y afiliados, sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado e IC 95 % de Wilson con n efectivo de Kish |
| `n_ef` | n efectivo de Kish |
| `aviso` | `n<100` si la celda tiene menos de 100 casos |
| `peso_usado` | Peso aplicado |
