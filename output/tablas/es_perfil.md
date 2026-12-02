# es_perfil.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Perfil de los afiliados: de cada 100 afiliados, cuántos tienen cada característica, por periodo y por ronda, comparado con todos los asalariados.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`, función `perfil`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish (cada categoría como indicador 0/1).
- **Universo:** asalariados ocupados de 16 a 64 años (U1). «Afiliados» = `mbtru` = 1.

| Columna | Contenido |
|---|---|
| `grupo` | «Afiliados» o «Todos los asalariados» |
| `nivel` | «periodo» (2002-2010, 2014-2018, 2020-2023) o «ronda» |
| `periodo`, `ronda`, `anio` | Periodo o ronda y año |
| `variable` | Sexo, Edad (16-34, 35-49, 50-64), Estudios, Sector (desde 2008), Contrato (desde 2004), Jornada, Clase (cualificación), Clase (tipo de trabajo), Tamaño del centro, Edad media |
| `categoria` | Categoría (en «Edad media», «Años») |
| `pct`, `ic_inf`, `ic_sup` | % ponderado sobre los casos válidos de la variable, con IC 95 % (en «Edad media», la media en años, sin IC) |
| `n_validos` | Casos válidos sin ponderar |
| `aviso` | `n<100` cuando hay menos de 100 casos válidos (frecuente por ronda) |
| `peso` | Peso usado |

**Lectura:** es una distribución, no una tasa. Un grupo puede ganar peso entre los afiliados solo porque crece entre los asalariados; por eso se compara con «Todos los asalariados».
