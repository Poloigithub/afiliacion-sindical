# cis_serie_reproduccion.csv

[← Informe](../informe.md) · [Validación](../../docs/validacion.md)

Reproducción de los marginales publicados por el CIS para la pregunta de afiliación, como comprobación de que cada fichero se lee bien (serie CIS, paso 0). No es todavía la serie armonizada.

- **Script:** `src/cis_serie/00_inventario.py`.
- **Base:** todas las filas, N.C. incluido, como publica el CIS. Por eso `actual` + `pasado` + `nunca` no suma 100.
- **Pesos:** 3005 y 3195 ninguno (ficha técnica: «Ponderación: no procede»); 3135 `PESO2`; 3436 y 3490 `PESO`; 3462 y 3506 `PESOFIN`.

| Columna | Contenido |
|---|---|
| `estudio` | Código CIS |
| `medida` | `actual`, `pasado`, `nunca`; en 3436 `alguna_vez` (menciona «Sindicatos» entre las asociaciones a las que pertenece o perteneció) |
| `codigos` | Códigos de la variable de afiliación que forman la medida |
| `peso` | Peso usado |
| `pct_total_18mas` | % sobre toda la muestra. Es la cifra que se compara con la publicación |
| `pct_asal_18_64` | % sobre asalariados ocupados de 18 a 64 años (orientativo; el cálculo definitivo, con IC, es el paso 2) |

Resultado: las 7 publicaciones se reproducen con desviación 0,0 puntos (ver [docs/validacion.md](../../docs/validacion.md#serie-cis)).
