# hu_pruebas.csv

[← Cruce con las huelgas](../huelgas_afiliacion.md)

Todas las pruebas de correlación del cruce (H1, H4 y H5).

- **Script:** `src/cruce_huelgas/cruce.py`. Las series de huelga vienen de `huelgas-2026/analisis/series/` (Ministerio de Trabajo y Seguridad Social).

| Columna | Contenido |
|---|---|
| `hipotesis` | H1, H4 o H5 |
| `x`, `y` | Variables correlacionadas. «a \| b» es una correlación parcial de a con y, a igual b (residuos de los rangos) |
| `muestra` | Observaciones usadas |
| `n`, `rho`, `p` | Número de observaciones, ρ de Spearman y p-valor por permutación (9.999) |
