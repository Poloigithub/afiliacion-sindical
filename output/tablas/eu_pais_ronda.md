# eu_pais_ronda.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Tasa de afiliación por país y ronda de la ESS.

- **Fuente:** ESS, todos los países (ficheros integrados; ronda 10 con el fichero cara a cara y el autocumplimentado).
- **Script:** `src/08_europa.py`.
- **Universo:** asalariados ocupados de 16 a 64 años. **Peso:** `pspwght` (dentro de cada país).

| Columna | Contenido |
|---|---|
| `cntry`, `pais` | Código ISO y nombre |
| `ronda`, `anio` | Ronda y año |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
