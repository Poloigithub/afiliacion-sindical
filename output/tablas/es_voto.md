# es_voto.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Comportamiento electoral según la situación de afiliación: participación en las últimas generales (todas las rondas) y bloque votado en las generales de noviembre de 2019 (ronda 10) y julio de 2023 (ronda 11).

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** población de 16 años o más.

| Columna | Contenido |
|---|---|
| `analisis` | «Votó en las últimas generales» (entre quienes podían votar) o «Bloque votado (votantes)» |
| `ronda`, `anio`, `eleccion` | Ronda, año y elección de referencia |
| `situacion` | Afiliados · Antiguos afiliados · Nunca afiliados |
| `categoria` | «Sí» o el bloque: PSOE · Sumar / Unidas Podemos (incluye En Comú Podem, Más País, Compromís) · Nacionalistas y regionalistas · PP (en 2019 incluye Navarra Suma) · Vox · Otros, blanco y nulo (incluye Ciudadanos en 2019) |
| `n`, `n_afiliados` | Casos y afiliados sin ponderar |
| `tasa`, `ic_inf`, `ic_sup` | % ponderado de afiliados e IC 95 % |
| `n_ef`, `aviso` | n efectivo de Kish y aviso de n < 100 |
| `peso` | Peso usado |
