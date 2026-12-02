# tasas_validacion.csv

[← Informe](../informe.md) · [Validación](../../docs/validacion.md)

Comparación automática entre las tasas publicadas y las obtenidas. El umbral de aviso es una diferencia de más de 2 puntos.

- **Fuente:** ESS (España).
- **Script:** `src/04_tasas.py`, lista `PUBLICADAS`.
- **Peso:** `pspwght`.
- **Universo:** `U2` (asalariados actuales o pasados de 16 años o más). Es una hipótesis: Martín Artiles (2023) no precisa su universo.

| Columna | Contenido |
|---|---|
| `estudio`, `indicador`, `fuente` | Publicación, cifra y página |
| `ronda`, `universo`, `universo_desc` | Ronda ESS y universo usados |
| `publicado` | Valor publicado (%) |
| `obtenido`, `ic_inf`, `ic_sup`, `n` | Valor obtenido (%), IC 95 % y n sin ponderar |
| `diferencia_pp` | Obtenido − publicado, en puntos porcentuales |
| `estado` | `OK` si la diferencia es de 2 puntos o menos; si no, `AVISO` |
| `peso` | Peso usado |

**Lo que aún no compara:**
- **Tipología de Martín Artiles:** se validará en el paso 5.
- **Funcas:** sus cifras dependen del ISSP, que está bloqueado.
