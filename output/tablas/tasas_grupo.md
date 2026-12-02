# tasas_grupo.csv

[← Informe](../informe.md) · [Variables](../../docs/variables.md)

Tasa de afiliación sindical actual por grupo, para cada ronda y para todas las rondas agregadas, en los dos universos.

- **Fuente:** European Social Survey, rondas 1–11, España.
- **Script:** `src/04_tasas.py`.
- **Peso:** `pspwght`.
- **Intervalo:** IC 95 % de Wilson con el n efectivo de Kish.

| Columna | Contenido |
|---|---|
| `universo`, `universo_desc` | `U1` asalariados ocupados de 16 a 64 años · `U2` asalariados actuales o pasados de 16 años o más (ver [tasas_ronda.md](tasas_ronda.md)) |
| `variable` | Edad, Sexo, Estudios, Contrato, Jornada, Sector, Ocupación (ISCO 1 dígito) |
| `categoria` | Categoría del grupo (recodificaciones en [docs/variables.md](../../docs/variables.md)) |
| `ronda` | Número de ronda; «Todas (R1-R11 sin R6)» para el agregado; o «Periodo» para las filas por periodo |
| `anio` | Año de la ronda; «2002-2023» en el agregado; el periodo (2002-2010, 2014-2018, 2020-2023) en las filas «Periodo» |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado e IC 95 % |
| `n_ef` | n efectivo de Kish |
| `aviso` | `n<100` cuando la celda tiene menos de 100 casos: hay 170 filas así, sobre todo en los cruces por ronda |
| `peso` | Peso usado |

**Disponibilidad por variable**
- **Contrato:** desde 2004.
- **Sector:** desde 2008. Público = `tporgwk` 1–3.
- **Ocupación:** ISCO-88 hasta 2010 e ISCO-08 desde 2012. A un dígito los grandes grupos son comparables, pero no idénticos.
- **Jornada:** parcial = menos de 30 horas semanales (`wkhtot`, horas extra incluidas).

**Agregado:** el agregado pondera cada ronda según su tamaño muestral, no según la población de cada año.

Gráfico (U1, agregado): [tasas_grupo.png](../graficos/tasas_grupo.png).
