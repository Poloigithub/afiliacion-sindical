# tipologia_clusters.csv

[← Informe](../informe.md) · [Validación](../../docs/validacion.md)

Tamaño de cada clúster para k = 3, 4 y 5, y comparación con la tabla 5 de Martín Artiles (2023) en la solución elegida (k = 4, versión réplica).

- **Fuente:** ESS, España, afiliados actuales (`mbtru` = 1).
- **Script:** `src/05_tipologia.py`.

| Columna | Contenido |
|---|---|
| `version`, `periodo`, `k` | Versión, periodo y número de clústeres (ver [tipologia_k.md](tipologia_k.md)) |
| `elegido` | Verdadero en la solución elegida (k = 4) |
| `cluster` | Número de clúster de Ward (arbitrario) |
| `etiqueta` | Nombre del clúster. Réplica: reglas explícitas basadas en la descripción del artículo (`etiquetar_replica` en el script; ver [metodología](../../docs/metodologia.md#tipología-mca--ward)). Variante: las dos categorías más sobrerrepresentadas. Un sufijo «(2)» indica que dos clústeres cumplen la misma regla |
| `n` | Afiliados en el clúster (sin ponderar) |
| `pct` | % de afiliados, sin ponderar (comparable con el artículo) |
| `pct_ponderado` | % de afiliados ponderado con `pspwght` |
| `referencia_ma` | % publicado por Martín Artiles (2023, tabla 5) para la clase equivalente. Si salen fusionadas, «baja de servicios y precariado» se compara con la suma 20 + 3 = 23 % |
| `diferencia_pp` | `pct` − `referencia_ma`, en puntos |
| `estado` | `OK` si la diferencia es de 2 puntos o menos; si no, `AVISO` |

**Resultado:** la réplica **no reproduce** el reparto publicado. Todas las clases comparables se desvían más de 2 puntos. Ver [docs/validacion.md](../../docs/validacion.md).
