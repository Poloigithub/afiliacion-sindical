# cis_serie_inventario.csv

[← Informe](../informe.md) · [Fuentes](../../docs/fuentes.md)

Inventario de los estudios del CIS que preguntan por afiliación sindical (serie CIS, paso 0). Una fila por estudio.

- **Script:** `src/cis_serie/00_inventario.py`.
- **Origen:** metadatos de cada `.sav` (nombres de variable, etiquetas y códigos) y fichas técnicas `FT*.pdf` (fecha, modo, universo y peso oficial).
- **3490** se incluye solo como candidato: ya se usa en el pipeline principal (`src/03_load_cis.py`) y no estaba en la lista inicial de la serie.

| Columna | Contenido |
|---|---|
| `estudio`, `fecha_campo`, `modo` | Código CIS, mes o meses de campo y modo de entrevista |
| `universo_muestral` | Universo de la ficha técnica. **3005 y 3195 solo entrevistan a personas de nacionalidad española**; el resto, a residentes |
| `n` | Entrevistas en el fichero |
| `var_sindicato`, `etiqueta_var`, `categorias` | Variable de afiliación, su etiqueta y sus códigos tal como vienen en el `.sav` |
| `peso`, `peso_ccaa` | Peso para España (el que indica la ficha técnica) y peso autonómico si existe |
| `n_asal_18_64` | Casos sin ponderar del universo principal: personas que trabajan, asalariadas, de 18 a 64 años |
| `n_asal_18_64_cv` | Lo mismo en la Comunitat Valenciana (`CCAA` = 10) |
| `n_cv_18mas` | Todas las personas entrevistadas en la Comunitat Valenciana |
| `edad` … `clase` | Variable disponible para cada concepto, o «no». En 3005, 3135 y 3195 el contrato sale de la situación profesional (fijo / eventual) |
