# tipologia_discriminacion.csv

[← Informe](../informe.md)

Medidas de discriminación de cada variable activa en las 2 dimensiones del MCA. Equivale a la tabla 4 de Martín Artiles (2023).

- **Fuente:** ESS, España, afiliados actuales.
- **Script:** `src/05_tipologia.py`.

| Columna | Contenido |
|---|---|
| `version`, `periodo` | Versión y periodo |
| `variable` | Variable activa |
| `dim1`, `dim2` | Medida de discriminación (razón de correlación η² de la variable con las coordenadas de los individuos en cada dimensión; de 0 a 1) |
| `media` | Media de las dos dimensiones |
| `inercia_dim1_pct`, `inercia_dim2_pct` | % de la inercia total de cada dimensión (sin corrección de Benzécri) |
| `ma_dim1`, `ma_dim2` | Valores publicados en la tabla 4 del artículo (solo versión réplica). Su «sector de actividad» se compara con nuestro «tipo de organización» |

La inercia del MCA no es comparable con la «varianza explicada del 81 %» del artículo. Esa cifra parece venir del procedimiento de SPSS (homogeneidad/CATPCA), que mide otra cosa.
