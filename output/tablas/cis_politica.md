# cis_politica.csv

[← Informe](../informe.md) · [Metodología](../../docs/metodologia.md) · [Web](../../web/index.html)

CIS 3490: participación sindical activa, motivos para pertenecer y para dejarlo, voto en 2023, participación electoral, ideología, dificultad para llegar a fin de mes y tasa de afiliación por clase subjetiva.

- **Fuente:** CIS 3490 (diciembre de 2024), `data/interim/cis3490.parquet`.
- **Script:** `src/09_cis_politica.py`.
- **Peso:** `PESO` (España) y `PESOCCAA` (Comunitat Valenciana). IC 95 % de Wilson con n efectivo de Kish.
- **Universo:** asalariados de 18 a 64 años, salvo los motivos (población de 18 años o más, porque hay pocos afiliados asalariados).

| Columna | Contenido |
|---|---|
| `bloque` | Análisis: participación activa, tasa por clase subjetiva, voto 2023, votó en 2023, fin de mes, ideología media, motivos |
| `ambito` | España o Comunitat Valenciana (en la CV casi todo tiene n < 100) |
| `universo` | Población |
| `grupo` | Afiliados · Antiguos afiliados · Nunca afiliados, o «Clase subjetiva» |
| `categoria` | Categoría (partido, motivo, clase…) |
| `n`, `n_si` | Casos y casos que cumplen la categoría |
| `valor`, `ic_inf`, `ic_sup` | % ponderado e IC 95 % (en «Ideología media», la media de 1 a 10, sin IC) |
| `n_ef`, `aviso`, `peso` | n efectivo, aviso y peso |
