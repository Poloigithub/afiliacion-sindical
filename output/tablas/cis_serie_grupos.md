# cis_serie_grupos.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md#serie-cis)

Tasas de afiliación por grupo de las **series A**, en asalariados ocupados de 18 a 64 años. Por estudio y con los dos estudios de cada serie agrupados («A1 agrupada (3005+3195)», «A2 agrupada (3462+3506)»), que comparten pregunta, modo y universo.

- **Script:** `src/cis_serie/02_tasas.py`.
- **Disponibilidad:** el contrato solo existe en A1; la jornada solo en A2. El sector y la ocupación, en las dos.
- **Pesos:** 3005 y 3195 ninguno (ficha técnica: «Ponderación: no procede»); 3135 `PESO2`; 3490 `PESO` (España) y `PESOCCAA` (Comunitat Valenciana); 3436 `PESO` y `PESOCCAA`; 3462 y 3506 `PESOFIN`.

| Columna | Contenido |
|---|---|
| `serie`, `estudio` | Serie y estudio (o serie agrupada) |
| `variable`, `categoria` | Sexo, Edad, Estudios, Ocupación, Contrato, Sector o Jornada, y su categoría (ver [docs/variables.md](../../docs/variables.md#serie-cis-cis_serieparquet)) |
| `medida` | «Actual» o «Alguna vez» |
| `n`, `n_afiliados` | Casos válidos y afiliados, sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado e IC 95 % de Wilson con n efectivo de Kish |
| `n_ef` | n efectivo de Kish |
| `aviso` | `n<100` si la celda tiene menos de 100 casos |
| `peso_usado` | Peso aplicado |
