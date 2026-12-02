# es_modelo.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

Regresión logística de estar afiliado: odds ratios de cada característica con las demás constantes.

- **Fuente:** ESS, España (`data/interim/ess_es.parquet`).
- **Script:** `src/07_espana_detalle.py`.
- **Peso:** `pspwght`. IC 95 % de Wilson con n efectivo de Kish; `aviso` = `n<100` cuando hay menos de 100 casos.
- **Universo:** asalariados ocupados de 16 a 64 años (U1), salvo que se indique otra cosa.
- **Modelo:** GLM binomial (logit) con pesos `pspwght` normalizados a media 1 y errores robustos (HC1). Rondas 4-11 sin la 6 (el sector existe desde 2008); casos completos; se excluye el sector «Otro». Incluye efectos fijos de ronda.

| Columna | Contenido |
|---|---|
| `termino` | Término del modelo (formato de statsmodels) |
| `coef` | Coeficiente (log-odds) |
| `odds_ratio`, `or_ic_inf`, `or_ic_sup` | Odds ratio e IC 95 %. > 1 aumenta y < 1 reduce la probabilidad relativa de estar afiliado frente a la categoría de referencia |
| `p_valor` | p-valor robusto |
| `variable`, `categoria`, `referencia` | Variable, categoría y categoría de referencia (hombre, 35-44, secundarios, indefinido, completa, privado, 25-99, ronda 11) |
| `n` | Casos en el modelo |
| `pseudo_r2_mcfadden` | Ajuste global |
