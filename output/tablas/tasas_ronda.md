# tasas_ronda.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md)

Tasa de afiliación sindical actual en España por ronda de la ESS, para dos universos.

- **Fuente:** European Social Survey, rondas 1–11, España (`data/interim/ess_es.parquet`).
- **Script:** `src/04_tasas.py`.
- **Afiliado:** `mbtru` = 1 («Yes, currently»). Los antiguos afiliados cuentan como no afiliados. Los perdidos quedan fuera del denominador.
- **Peso:** `pspwght` (post-estratificación con el peso de diseño incluido).
- **Intervalo:** IC 95 % de Wilson calculado con el n efectivo de Kish.

| Columna | Contenido |
|---|---|
| `universo` | `U1` = asalariados ocupados de 16 a 64 años (`pdwrk` = 1, `emplrel` = 1). `U2` = asalariados actuales o pasados de 16 años o más (`emplrel` = 1), la mejor aproximación al universo de Martín Artiles (2023) |
| `universo_desc` | Descripción del universo |
| `ronda`, `anio` | Ronda de la ESS y año de referencia (2023 para la ronda 11) |
| `modo` | «cara a cara» o «autocumplimentado» (ronda 10) |
| `n` | Casos sin ponderar con afiliación válida |
| `n_afiliados` | Afiliados sin ponderar |
| `tasa` | % de afiliados, ponderado |
| `ic_inf`, `ic_sup` | Límites del IC 95 %, en % |
| `n_ef` | n efectivo de Kish |
| `aviso` | `n<100` si la celda tiene menos de 100 casos; `sin datos` en 2012 |
| `peso` | Peso usado |

**Notas**
- **2012 (ESS6):** no tiene datos porque la ronda no recoge la afiliación para España.
- **2020 (ESS10):** se hizo en modo autocumplimentado y no es directamente comparable con las demás rondas.

Gráfico: [tasas_ronda.png](../graficos/tasas_ronda.png).
