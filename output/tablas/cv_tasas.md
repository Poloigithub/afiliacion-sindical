# cv_tasas.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md#comunitat-valenciana)

Tasa de afiliación sindical actual de los asalariados en la Comunitat Valenciana, junto con la de España en la misma fuente y el mismo universo como referencia.

- **Script:** `src/06_cv.py`.
- **Intervalo:** IC 95 % de Wilson con n efectivo de Kish.
- **No se combinan las dos fuentes:** difieren en la pregunta, el modo de entrevista, el universo y el periodo.

| Fuente | Universo | Afiliado | Peso | Periodo |
|---|---|---|---|---|
| ESS | Asalariados ocupados de 16 a 64 años (`pdwrk` = 1, `emplrel` = 1); CV = región ES52 | `mbtru` = 1 | `pspwght` | Rondas 3–11 (2006–2023) sin la 6: las rondas 1–2 no tienen región y la 6 no tiene afiliación para España |
| CIS 3490 | Asalariados de 18 a 64 años (`SITLAB` = 1, `RELALAB` = 1); CV = `CCAA` 10 | `ASOCIACIONES_2` = 1 o 2 (pertenece, participe o no) | `PESO` (España) y `PESOCCAA` (Comunitat Valenciana) | Diciembre de 2024 |

| Columna | Contenido |
|---|---|
| `fuente`, `universo` | Encuesta y universo |
| `ambito` | «España» o «Comunitat Valenciana» |
| `periodo` | ESS: agregado 2006–2023, uno de tres periodos o una ronda concreta. CIS: diciembre de 2024 |
| `variable`, `categoria` | «Total» o el grupo: sexo, edad, estudios, contrato, sector, jornada (ESS); sexo, edad, estudios (CIS). Los grupos solo se calculan para la Comunitat Valenciana |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado e IC 95 % |
| `n_ef` | n efectivo de Kish |
| `aviso` | `n<100`: celda con menos de 100 casos. Son 22 de las 42 filas de la Comunitat Valenciana, entre ellas **todas las rondas sueltas de la ESS** y todos los grupos del CIS |
| `peso` | Peso usado |

Gráfico: [cv_comparacion.png](../graficos/cv_comparacion.png).
