# Fuentes de datos

[← README](../README.md) · [Variables](variables.md) · [Metodología](metodologia.md) · [Decisiones](decisiones.md)

*Actualizado el 2026-12-01. Las cifras de n salen de los ficheros descargados (`src/exploracion/inventario_ess.py`, `src/exploracion/cv_cis3490_provisional.py`) o de las fichas oficiales, como se indica en cada caso.*

## ESS: European Social Survey

| Campo | Valor |
|---|---|
| Organismo | ESS ERIC (European Social Survey European Research Infrastructure Consortium) |
| Acceso | ESS Data Portal, <https://ess.sikt.no/>. Registro gratuito |
| Rondas usadas | 1–11 (2002–2023). La 10 en su fichero autocumplimentado |
| Modo | Entrevista cara a cara (CAPI/PAPI), salvo en la ronda 10 en España: autocumplimentado (web/papel) por la COVID-19 |
| Universo de la encuesta | Residentes en hogares privados de 15 años o más (edad mínima observada en España: 14–16 según la ronda) |
| Universo de este proyecto | Asalariados ocupados de 16 a 64 años (provisional; ver [metodologia.md](metodologia.md)) |
| Ponderación | `pspwght` (post-estratificación) para estimaciones de un solo país. Ver [metodologia.md](metodologia.md#ponderación) |
| Condiciones de uso | Datos bajo licencia CC BY-NC-SA 4.0 y documentación bajo CC BY-SA 4.0. Hay que citar la ronda y la versión y no dar a entender respaldo de ESS ERIC. Sin restricciones para fines no lucrativos. No hay cláusula sobre IA |

### n de España por ronda (casos en el fichero)

| Ronda | Año | Fichero | Edición | DOI | n España |
|---|---|---|---|---|---|
| 1 | 2002 | `ESS1e06_7` | 6.7 | 10.21338/ess1e06_7 | 1.729 |
| 2 | 2004 | `ESS2e03_6` | 3.6 | *pendiente de anotar* | 1.663 |
| 3 | 2006 | `ESS3e03_7` | 3.7 | *pendiente de anotar* | 1.876 |
| 4 | 2008 | `ESS4e04_6` | 4.6 | *pendiente de anotar* | 2.576 |
| 5 | 2010 | `ESS5e03_6` | 3.6 | *pendiente de anotar* | 1.885 |
| 6 | 2012 | `ESS6e02_7` | 2.7 | *pendiente de anotar* | 1.889 (sin `mbtru`) |
| 7 | 2014 | `ESS7e02_3` | 2.3 | *pendiente de anotar* | 1.925 |
| 8 | 2016 | `ESS8e02_3` | 2.3 | *pendiente de anotar* | 1.958 |
| 9 | 2018 | `ESS9e03_3` | 3.3 | *pendiente de anotar* | 1.668 |
| 10 | 2020 | `ESS10e03_3` (cara a cara) | 3.3 | *pendiente de anotar* | **0** |
| 10 | 2020 | `ESS10SCe03_2` (autocumplimentado) | 3.2 | 10.21338/ess10sce03_2 | 2.283 |
| 11 | 2023 | `ESS11e04_2` | 4.2 | 10.21338/ess11e04_2 | 1.844 |

Los DOI pendientes se copiarán de la página de cada fichero en el portal: se ven en el encabezado, «DOI: https://doi.org/…».

**Cita** (formato que pide ESS ERIC; se completará ronda a ronda con el texto exacto del portal):
> European Social Survey European Research Infrastructure (ESS ERIC) (año). *ESSn – integrated file, edition x.y* [Data set]. Sikt – Norwegian Agency for Shared Services in Education and Research. https://doi.org/10.21338/…

## CIS 3490 «Participación política»

| Campo | Valor (ficha técnica `FT3490.pdf`) |
|---|---|
| Organismo | Centro de Investigaciones Sociológicas (CIS) |
| Acceso | <https://www.cis.es/es/estudios/participacion-politica>. Descarga de `MD3490.zip` con formulario (correo obligatorio) |
| Fecha de campo | Del 12 al 18 de diciembre de 2024 |
| Ámbito y universo | Nacional. Población residente en España de 18 años o más |
| Modo | Entrevista telefónica asistida por ordenador (CATI). Fijos 18,9 % y móviles 81,1 %, con cuotas |
| Muestra | Diseñada: 4.000. Realizada: 2.562. Comunitat Valenciana: 312 realizadas (433 diseñadas) |
| Asalariados de 18 a 64 años (cálculo propio) | España: 1.279. Comunitat Valenciana: 163 |
| Universo de este proyecto | Asalariados (`SITLAB` = 1 y `RELALAB` = 1) de 18 a 64 años |
| Ponderación | `PESO` («Ponderación con ajuste por Estudios») para España. `PESOCCAA` («Ponderación autonómica») para estimaciones de cada comunidad |
| Condiciones de uso | Reutilización libre según la Ley 37/2007. Hay que citar «Origen de los datos: Centro de Investigaciones Sociológicas», no desnaturalizar la información, no sugerir respaldo del CIS y mencionar la fecha de actualización. No hay cláusula sobre IA |
| Fichero | `MD3490.zip`: `3490.sav`, `3490_etiq.csv`, `3490_num.csv`, `DA3490`/`ES3490` (formato ASCII), `codigo3490.pdf`, `FT3490.pdf`, `cues3490.pdf` |

**Cita**:
> Centro de Investigaciones Sociológicas (2024). *Participación política* (Estudio 3490) [Microdatos]. Madrid: CIS. Origen de los datos: Centro de Investigaciones Sociológicas.

### CIS 3435 (descartado)

El planteamiento inicial hablaba del «CIS 3436 (enero 2024)» como barómetro. El barómetro de enero de 2024 es el **3435**, y su cuestionario (`Cues3435.pdf`) **no incluye ninguna pregunta de afiliación sindical**, así que se descartó. El 3436 sí existe, pero es «Tendencias de asociacionismo en España», con una medida espontánea de pertenencia pasada o presente. Ver [decisiones.md](decisiones.md).

## CIS: estudios de la serie de afiliación

Descargados el 2026-12-02 y 2026-12-03 desde la ficha de cada estudio en <https://www.cis.es/es/estudios/catalogo> («Fichero datos», con el mismo formulario que el 3490). Los documentos públicos (cuestionario, ficha técnica y resultados) se obtuvieron con la API de datos.gob.es (publicador `EA0040772`). Condiciones de uso: las del 3490. Sumas SHA-256 en `data/raw/cis/SHA256SUMS` de la copia local.

| Estudio | Título | Campo | Modo (ficha técnica) | n | Peso | Fichero |
|---|---|---|---|---|---|---|
| 3005 | Barómetro de noviembre 2013 | 1-13 nov. 2013 | Personal en domicilio | 2.472 | No procede | `MD3005.zip` |
| 3135 | Los ciudadanos y el Estado / Orientaciones hacia el trabajo (ISSP) | 11 abr.-29 jun. 2016 | Personal en domicilio | 1.834 | `PESO2` | `MD3135.zip` |
| 3195 | Barómetro de noviembre 2017 | 1-15 nov. 2017 | Personal en domicilio | 2.482 | No procede | `MD3195.zip` |
| 3436 | Tendencias de asociacionismo en España | 11-23 ene. 2024 | Telefónica (CATI) | 5.973 | `PESO`, `PESOCCAA` | `MD3436.zip` |
| 3462 | Encuesta Social General Española 2024 / Salud II (ISSP) | 6 may.-30 jul. 2024 | Autoadministrada: 1.603 internet, 456 papel | 2.059 | `PESOFIN` | `MD3462.zip` |
| 3506 | Encuesta Social General Española 2024 (II) / Familia y género IV (ISSP) | 13 mar.-25 may. 2025 | Autoadministrada: 1.343 internet, 379 papel | 1.722 | `PESOFIN` | `MD3506.zip` |

3005 y 3195 entrevistan solo a población de nacionalidad española; el resto, a residentes. Cada `.zip` se descomprime en `data/raw/cis/<código>/datos/`. Inventario completo: [cis_serie_inventario.md](../output/tablas/cis_serie_inventario.md).

**Cita** (ejemplo):
> Centro de Investigaciones Sociológicas (2025). *Encuesta Social General Española 2024 (II)* (Estudio 3506) [Microdatos]. Madrid: CIS. Origen de los datos: Centro de Investigaciones Sociológicas.

## ISSP: International Social Survey Programme (no usado)

| Campo | Valor (fichas de GESIS Search) |
|---|---|
| Organismo | ISSP Research Group. Distribución: GESIS – Leibniz-Institut für Sozialwissenschaften |
| Acceso | <https://search.gesis.org/>. Clase de acceso A (investigación académica y docencia) |
| Condiciones de uso | GESIS Data Usage Terms (vigentes desde el 04-02-2026). El §4 **prohíbe el uso de sistemas de IA para procesar los datos**, con excepciones a petición del usuario. Por eso **no se ha descargado nada** |

| Estudio | Número | Versión | ¿España? | Fichero SPSS |
|---|---|---|---|---|
| Work Orientations I–IV Cumulation | ZA8797 | 1.0.0 | Sí | `ZA8797_v1-0-0.sav.zip` (4,9 MB) |
| ISSP 2022, Family and Changing Gender Roles V | ZA10000 | 2.0.0 | Sí | `ZA10000_v2-0-0.sav` (28,0 MB) |
| ISSP 2023, National Identity & Citizenship | ZA10010 | 1.0.0 | **No** | — |
| ISSP 2024, Digital Societies I | ZA10020 | 2.0.0 | Sí, n = 1.594. Campo en España: 26-01-2026 a 01-05-2026 | `ZA10020_v2-0-0.sav.zip` (3,8 MB) |

## Publicaciones de referencia

| Referencia | Acceso | Copia local |
|---|---|---|
| Martín Artiles, A. (2023). ¿Representan los sindicatos a la clase trabajadora? Ideología y política en España (2002-2020). *Sociología del Trabajo*, 102, 37-52. https://doi.org/10.5209/stra.85831 | Acceso abierto: <https://revistas.ucm.es/index.php/STRA/article/view/85831> | `docs/referencias/martin_artiles_2023_stra85831.pdf` (no versionado) |
| Funcas, *Focus on Spanish Society* (febrero de 2026) | *Pendiente de localizar* | — |
