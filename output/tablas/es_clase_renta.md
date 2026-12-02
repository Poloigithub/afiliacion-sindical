# es_clase_renta.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Tasa de afiliación por clase (esquema de Oesch simplificado), por decil de ingresos del hogar y por percepción subjetiva de los ingresos.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.
- **Clase:** construida desde la ocupación ISCO con `comun.clase_oesch` (ver [metodología](../../docs/metodologia.md#clase-social-esquema-de-oesch)).

| Columna | Contenido |
|---|---|
| `variable` | «Clase: nivel de cualificación», «Clase: lógica de trabajo», «Decil de ingresos del hogar» (2008-2023), «Percepción de los ingresos», «Clase: nivel × sexo» |
| `categoria` | Categoría |
| `sexo` | Solo en «Clase: nivel × sexo» |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
| `periodo` | Agregado («2002-2023», o «2008-2023» en los deciles) o periodo (2002-2010, 2014-2018, 2020-2023; en los deciles el primero es «2008-2010») |
