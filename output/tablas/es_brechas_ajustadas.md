# es_brechas_ajustadas.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Tasas observadas frente a tasas ajustadas por el modelo logístico, por sexo, edad, sector, contrato y jornada.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.

| Columna | Contenido |
|---|---|
| `variable`, `categoria` | Grupo |
| `tasa_bruta` | % ponderado observado en la muestra del modelo |
| `tasa_ajustada` | Probabilidad media predicha si todos los casos tuvieran esa categoría y conservaran el resto de sus características (efecto marginal medio) |
| `n` | Casos del grupo en la muestra del modelo |
| `nota` | Definición |
