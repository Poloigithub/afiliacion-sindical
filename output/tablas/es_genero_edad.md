# es_genero_edad.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Análisis de género y edad: tasas por sexo, edad y sus cruces con ronda, sector, contrato y jornada, y peso de las mujeres entre afiliados y asalariados.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.

| Columna | Contenido |
|---|---|
| `periodo` | «2002-2023» (agregado) o el periodo (2002-2010, 2014-2018, 2020-2023); los cruces por ronda solo tienen agregado |
| `analisis` | Cruce: «Sexo», «Sexo × edad», «Sexo × edad (3 grupos)», «Sexo × ronda», «Edad × ronda», «Sexo × sector», «Sexo × contrato», «Sexo × jornada», «Edad × contrato», «Edad × sector», «Mujeres entre afiliados y asalariados» |
| `sexo`, `grupo_edad`, `edad3`, `ronda`, `sector`, `contrato`, `jornada` | Categorías del cruce (vacías si no aplican). `edad3`: 16-34, 35-49, 50-64 |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
| `pct_mujeres_afiliados`, `pct_mujeres_asalariados` | Solo en «Mujeres entre afiliados y asalariados»: % ponderado de mujeres entre afiliados y entre todos los asalariados, por ronda |
