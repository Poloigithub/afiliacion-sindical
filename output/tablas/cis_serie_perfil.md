# cis_serie_perfil.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md#serie-cis)

Perfil del afiliado en las **series A**: composición de los afiliados actuales frente a la de todos los asalariados ocupados de 18 a 64 años. Por estudio y con cada serie agrupada.

- **Script:** `src/cis_serie/03_perfil.py`.
- **Porcentajes** ponderados sobre los casos válidos de cada variable; cada bloque suma 100.
- **Pesos:** 3005 y 3195 ninguno (ficha técnica: «Ponderación: no procede»); 3135 `PESO2`; 3490 `PESO` (España) y `PESOCCAA` (Comunitat Valenciana); 3436 `PESO` y `PESOCCAA`; 3462 y 3506 `PESOFIN`.

| Columna | Contenido |
|---|---|
| `serie`, `estudio`, `variable`, `categoria` | Como en [cis_serie_grupos](cis_serie_grupos.md) |
| `pct_asalariados` | % de la categoría entre todos los asalariados |
| `pct_afiliados` | % de la categoría entre los afiliados |
| `diferencia` | `pct_afiliados` − `pct_asalariados`, en puntos: positiva si la categoría está sobrerrepresentada entre los afiliados |
| `n_asalariados`, `n_afiliados` | Casos válidos sin ponderar |
| `peso_usado`, `aviso` | Peso aplicado; `n<100` si hay menos de 100 afiliados |
