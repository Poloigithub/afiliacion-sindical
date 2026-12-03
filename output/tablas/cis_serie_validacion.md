# cis_serie_validacion.csv

[← Informe](../informe.md) · [Validación](../../docs/validacion.md#serie-cis)

Paso 3 de la serie CIS: marginales publicados por el CIS frente a los obtenidos con el fichero armonizado (`data/interim/cis_serie.parquet`). Base: toda la muestra, N.C. incluido, como publica el CIS.

- **Script:** `src/cis_serie/02_tasas.py`, que se detiene si alguna fila supera 0,5 puntos o si la n de 3005 o 3195 no coincide con la publicada.
- **Pesos:** 3005 y 3195 ninguno (ficha técnica: «Ponderación: no procede»); 3135 `PESO2`; 3490 `PESO` (España) y `PESOCCAA` (Comunitat Valenciana); 3436 `PESO` y `PESOCCAA`; 3462 y 3506 `PESOFIN`.

| Columna | Contenido |
|---|---|
| `estudio`, `categoria`, `codigos` | Estudio, categoría publicada y códigos de la variable de afiliación |
| `peso` | Peso usado |
| `publicado`, `obtenido`, `diferencia` | % publicado, % obtenido y diferencia en puntos |
| `n`, `n_publicado` | Casos en el fichero y n publicada (solo en 3005 y 3195) |
| `estado` | `OK` si la diferencia es de 0,5 puntos o menos; `PARAR` si no |

Resultado: las 16 filas dan `OK`; la diferencia máxima es de 0,05 puntos.
