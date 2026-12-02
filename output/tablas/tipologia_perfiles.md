# tipologia_perfiles.csv

[← Informe](../informe.md)

Perfil de cada clúster de la solución elegida (k = 4) según las variables activas e ilustrativas. Equivale a la tabla 5 de Martín Artiles (2023).

- **Fuente:** ESS, España, afiliados actuales.
- **Script:** `src/05_tipologia.py`.
- **Ponderación:** sin ponderar.

| Columna | Contenido |
|---|---|
| `version`, `periodo`, `k` | Versión, periodo y número de clústeres |
| `tipo` | `activa` (entra en el MCA) o `ilustrativa` (solo describe) |
| `variable`, `categoria` | Variable y categoría |
| `etiqueta` | Nombre del clúster |
| `n` | Afiliados del clúster con esa categoría |
| `pct_columna` | % del clúster que tiene esa categoría (las categorías de una variable suman 100 dentro de cada clúster) |
| `pct_fila` | % de los afiliados con esa categoría que caen en cada clúster (suma 100 por categoría). **Es el formato de la tabla 5 del artículo** |

**Valores perdidos:** los porcentajes se calculan sobre los casos válidos de cada variable. El tipo de organización y los deciles de ingresos no existen antes de 2008.
