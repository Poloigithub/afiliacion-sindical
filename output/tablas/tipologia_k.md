# tipologia_k.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md#tipología-mca--ward)

Diagnóstico del número de clústeres (k = 3, 4 y 5) del clúster de Ward sobre las 2 dimensiones del MCA.

- **Fuente:** ESS, España, afiliados actuales.
- **Script:** `src/05_tipologia.py`.
- **Ponderación:** sin ponderar (MCA y Ward).

| Columna | Contenido |
|---|---|
| `version` | `replica`: las 5 variables activas de Martín Artiles (2023). `variante`: las variables del planteamiento del proyecto |
| `periodo` | `R1-R10 (2002-2020)` (réplica) o `R1-R11 (2002-2023)` (actualización). La ronda 6 no aporta casos |
| `k` | Número de clústeres |
| `n` | Afiliados analizados |
| `silueta` | Coeficiente de silueta medio (−1 a 1; más alto = clústeres mejor separados) |
| `calinski_harabasz` | Índice de Calinski-Harabasz (más alto = mejor) |
| `altura_fusion` | Altura de Ward de la fusión que pasaría de k a k − 1 clústeres |
| `altura_siguiente` | Altura de la fusión anterior, de k + 1 a k |
| `salto_relativo` | `altura_fusion` / `altura_siguiente`: un salto grande indica que k separa grupos nítidos |
| `cluster_min_pct` | % de afiliados en el clúster más pequeño |

Ningún criterio señala un k claramente mejor. La elección de k = 4 y su justificación están en [docs/metodologia.md](../../docs/metodologia.md#tipología-mca--ward).
