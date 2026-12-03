# Diccionario de variables

[← README](../README.md) · [Fuentes](fuentes.md) · [Metodología](metodologia.md)

*Actualizado el 2026-12-01. Nombres, etiquetas y códigos comprobados en los ficheros `.sav` (metadatos de `pyreadstat`) y en los codebooks. La armonización de la ESS está implementada en `src/01_load_ess.py` y produce `data/interim/ess_es.parquet` (ver [Variables armonizadas de la ESS](#variables-armonizadas-de-la-ess-ess_esparquet)).*

**Valores perdidos.** Con `pyreadstat`, los códigos declarados como perdidos de usuario se leen como `NaN`. En la ESS son 6/66 *Not applicable*, 7/77 *Refusal*, 8/88 *Don't know* y 9/99 *No answer*. En el CIS son 8 *N.S.*, 9 *N.C.* y 0 *N.P.* (se leen con `user_missing=True` para distinguirlos). Salvo que se diga otra cosa, los perdidos quedan fuera del denominador.

## ESS

### Disponibilidad por ronda (España)

| Variable | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10* | R11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `mbtru` | ✓ | ✓ | ✓ | ✓ | ✓ | **vacía** | ✓ | ✓ | ✓ | ✓ | ✓ |
| `agea`, `gndr`, `eisced` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `pdwrk`, `emplrel`, `wkhtot` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `wrkctra` | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tporgwk` | — | — | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `iscoco` (ISCO-88) | ✓ | ✓ | ✓ | ✓ | ✓ | — | — | — | — | — | — |
| `isco08` (ISCO-08) | — | — | — | — | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `regioaes` (numérica) | — | — | ✓ | ✓ | — | — | — | — | — | — | — |
| `region` (NUTS2, `ES52`) | — | — | — | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `pspwght`, `pweight`, `dweight` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `anweight` | ✓ | — | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

\* R10 = fichero autocumplimentado `ESS10SCe03_2`. En el fichero cara a cara (`ESS10e03_3`) España tiene 0 casos.

### Fichas de variables

| Variable original | Etiqueta | Códigos (originales) | Nombre armonizado | Recodificación |
|---|---|---|---|---|
| `mbtru` | Member of trade union or similar organisation | 1 Yes, currently · 2 Yes, previously · 3 No | `afiliado` | 1 → 1; 2, 3 → 0; perdidos → NaN |
| `agea` | Age of respondent, calculated | años | `edad` | Grupos 16–24, 25–34, 35–44, 45–54, 55–64 |
| `gndr` | Gender | 1 Male · 2 Female | `sexo` | 1 Hombre · 2 Mujer |
| `eisced` | Highest level of education, ES - ISCED | 0 no armonizable · 1–7 (ES-ISCED I a V2) · 55 Other | `estudios4` | Ver la tabla de variables armonizadas. 0 y 55 → NaN |
| `pdwrk` | Doing last 7 days: paid work | 0 Not marked · 1 Marked | — | Filtro de universo: = 1 |
| `emplrel` | Employment relation | 1 Employee · 2 Self-employed · 3 Working for own family business | — | Filtro de universo: = 1 |
| `wrkctra` | Employment contract unlimited or limited duration | 1 Unlimited · 2 Limited · 3 No contract | `contrato` | 1 Indefinido · 2 Temporal · 3 Sin contrato |
| `tporgwk` | What type of organisation work/worked for | 1 Central or local government · 2 Other public sector (such as education and health) · 3 A state owned enterprise · 4 A private firm · 5 Self employed · 6 Other | `sector` | 1–3 → Público; 4–5 → Privado; 6 → Otro |
| `wkhtot` | Total hours normally worked per week in main job overtime included | horas | `jornada` | < 30 → Parcial; ≥ 30 → Completa |
| `iscoco` / `isco08` | Occupation, ISCO-88 (com) / ISCO-08 | códigos a 4 dígitos | `isco1` | Primer dígito. La conversión detallada ISCO-88 ↔ ISCO-08 queda pendiente (no la necesita la réplica de Martín Artiles) |
| `regioaes` | Region, Spain | 11–70 (52 = Comunidad Valenciana, comprobado en las etiquetas de R3 y R4) | `cv` | 52 → 1 |
| `region` | Region | NUTS2 `ES11`…`ES70` | `cv` | `ES52` → 1 |
| `pspwght` | Post-stratification weight including design weight | media ≈ 1 por país | `peso` | Sin cambios |
| `pweight` | Population size weight (must be combined with dweight or pspwght) | constante por país y ronda | — | Solo para comparar entre países |
| `anweight` | Analysis weight | = `pspwght` × `pweight` | — | No se usa en estimaciones de un solo país |

### Variables armonizadas de la ESS (`ess_es.parquet`)

Un registro por persona entrevistada en España: 21.296 en total. **No se filtra el universo**; cada paso lo elige con las banderas.

| Armonizada | Origen | Recodificación (antes → después) | Rondas |
|---|---|---|---|
| `ronda`, `anio`, `fichero`, `idno` | `essround`, nombre del fichero, `idno` | 1 → 2002 … 10 → 2020, 11 → 2023 | Todas |
| `modo` | — | R10 → «autocumplimentado»; resto → «cara a cara» | Todas |
| `afiliacion3` | `mbtru` | 1 Actual · 2 Antes · 3 Nunca | Todas menos R6 |
| `afiliado` | `mbtru` | 1 → 1; 2, 3 → 0 | Todas menos R6 |
| `edad`, `grupo_edad`, `edad_funcas`, `edad_16_64` | `agea` | 16–24 … 55–64 · 25–44 / 45–64 · indicador 16–64 | Todas |
| `sexo` | `gndr` | 1 Hombre · 2 Mujer | Todas |
| `eisced` | `eisced` | 1–7; 0 y 55 → NaN | Todas |
| `estudios4` | `eisced` | 1 → Primarios · 2, 4 → Secundarios · 3, 5 → FP · 6, 7 → Universitarios | Todas |
| `ocupado` | `pdwrk` | 1 → verdadero | Todas |
| `asalariado` | `emplrel` | 1 → verdadero (empleo actual **o último**) | Todas |
| `asalariado_ocupado` | `pdwrk`, `emplrel` | ambos = 1 | Todas |
| `actividad` | `mnactic` | Sin cambios (1 Paid work … 9 Other) | Todas |
| `relacion_laboral` | `emplrel` | 1 Asalariado · 2 Autónomo · 3 Negocio familiar | Todas |
| `contrato` | `wrkctra` | 1 Indefinido · 2 Temporal · 3 Sin contrato | R2–R11 |
| `sector` | `tporgwk` | 1–3 Público · 4–5 Privado · 6 Otro | R4–R11 |
| `organizacion_ma` | `tporgwk` | 1 AAPP · 2 Sanidad y educación · 3 Empresa pública · 4 Empresa privada · 5 Autónomo · 6 Otro (categorías de Martín Artiles) | R4–R11 |
| `horas`, `jornada` | `wkhtot` | < 30 → Parcial; ≥ 30 → Completa | Todas |
| `tamano` | `estsz` | 1 <10 · 2 10–24 · 3 25–99 · 4 100–499 · 5 500+ | Todas |
| `isco`, `isco_version`, `isco1` | `iscoco` / `isco08` | Código a 4 dígitos; versión; gran grupo = `isco // 1000` (0 = fuerzas armadas) | R1–5 ISCO-88; R6–11 ISCO-08 |
| `ingresos_decil` | `hinctnta` | 1–10 (J … H) | **R4–R11** |
| `ingresos_tramo12` | `hinctnt` | 1–12 (tramos de la tarjeta, **no son deciles**) | R1–R3 |
| `percepcion_ingresos` | `hincfel` | 1 Confortable · 2 Suficiente · 3 Difícil · 4 Muy difícil | Todas |
| `nuts2`, `cv` | `region` / `regioaes` | R5–11 `ES52`; R3–4 `regioaes` 52 → `ES52`; `cv` = (`nuts2` == `ES52`) | R3–R11 |
| `izq_der` | `lrscale` | 0 Left … 10 Right, sin cambios | Todas |
| `igualitarismo` | `gincdif` | **Invertida**: 6 − `gincdif`, así 5 = muy de acuerdo con que el gobierno reduzca las diferencias de ingresos (como en Martín Artiles) | Todas |
| `satisf_democracia`, `religiosidad` | `stfdem`, `rlgdgr` | 0–10, sin cambios | Todas |
| `pspwght`, `pweight`, `dweight`, `anweight` | Mismos nombres | `anweight` reconstruido como `pspwght × pweight` donde falta (`anweight_reconstruido` = verdadero) | Todas |

| `voto_participo` | `vote` | 1 Yes → 1; 2 No → 0; 3 Not eligible y perdidos → NaN | Todas |
| `voto_bloque` | `prtvtfes` (R10), `prtvtges` (R11) | Bloques: PSOE · Sumar / Unidas Podemos (UP, En Comú Podem, Más País, Compromís) · Nacionalistas y regionalistas (ERC, Junts, CUP, PNV, Bildu, CC, BNG, PRC, Teruel Existe, UPN) · PP (en 2019 con Navarra Suma) · Vox · Otros, blanco y nulo (en 2019 incluye Ciudadanos; en 2023, PACMA) | R10–R11 |

Resumen de n por ronda y variable: `data/interim/ess_es_resumen.csv`, generado por el script.

**Variables derivadas en los análisis** (no se guardan en el parquet):
- `edad3`: 16–34, 35–49 y 50–64.
- `cohorte`: año de la ronda − edad, en 5 tramos.
- `clase_logica` y `clase_nivel`: esquema de Oesch desde ISCO; ver [metodología](metodologia.md#clase-social-esquema-de-oesch).

### Rupturas de serie (ESS)

1. **Afiliación en R6 (2012).** `mbtru` está vacía (sistema) en los 1.889 casos de España, aunque el resto de países la tienen. Se comprobó también leyendo los perdidos de usuario. El codebook de la ronda no lo explica, así que hay que mirar la documentación nacional (*country deviations*). La serie española tiene un hueco en 2012.
2. **R10 (2020): modo autocumplimentado.** España está solo en `ESS10SCe03_2`. Respecto a otras rondas, sube mucho la proporción de universitarios (`eisced` 6–7: 803 de 2.283) y la no respuesta en `mbtru` (123 casos, frente a menos de 25 en las demás rondas). Hay que tratarla como ruptura de modo.
3. **Ocupación.** ISCO-88 (`iscoco`) en R1–R5 e ISCO-08 (`isco08`) en R6–R11. A un dígito los grandes grupos son comparables con cautelas. Para una clase social a partir de ocupaciones detalladas hay que armonizar las dos clasificaciones.
4. **Contrato.** `wrkctra` no existe en R1 (2002).
5. **Sector público/privado.** `tporgwk` no existe en R1–R3 (2002–2006). Pendiente de ver cómo lo resolvió Martín Artiles.
6. **Región.** No hay variable regional en R1–R2. R3–R4 usan un código numérico (`regioaes`) y R5–R11 NUTS2 (`region`).
7. **`anweight`.** No existe en R2–R3. Si hiciera falta, se reconstruye como `pspwght × pweight`.
8. **`eisced` = 55 («Other»).** Aparece en R5, R6 y R9 (de 1 a 8 casos) y se trata como perdido.
9. **Ingresos.** R1–R3 recogen 12 tramos (`hinctnt`) y R4–R11 deciles nacionales (`hinctnta`). Los deciles de ingresos que usa Martín Artiles solo existen desde 2008.

## CIS 3490

| Variable original | Etiqueta | Códigos | Nombre armonizado | Recodificación |
|---|---|---|---|---|
| `ASOCIACIONES_2` | Un sindicato (P.11 batería `ASOCIACIONES`) | 1 Pertenece y participa activamente · 2 Pertenece, pero no participa activamente · 3 Perteneció, pero en la actualidad no pertenece · 4 Nunca ha pertenecido · 8 N.S./N.R. · 9 N.C. | `afiliado` | 1, 2 → 1; 3, 4 → 0; 8, 9 → NaN |
| `SITLAB` | Situación laboral de la persona entrevistada | 1 Trabaja · 2–8 otras situaciones · 9 N.C. | — | Filtro de universo: = 1 |
| `RELALAB` | Situación profesional de la persona entrevistada | 1 Asalariado/a por cuenta ajena · 2 Empresario/a con asalariados · 3 Autónomo/a · 4 Ayuda familiar · 5 Cooperativa · 6 Otra · 9 N.C. · 0 N.P. | — | Filtro de universo: = 1 |
| `EDAD` | Edad de la persona entrevistada | años (18–94) | `edad` | Filtro 18–64 |
| `SEXO` | Sexo de la persona entrevistada | 1 Hombre · 2 Mujer | `sexo` | — |
| `OCU` | Ocupación de la persona entrevistada | CNO-11 a 1 dígito: 1–9, 10 militares/policías, 11 otra, 99 N.C. | `ocupacion` | *Pendiente* |
| `CCAA` | Comunidad autónoma | 1–19 (10 = Comunitat Valenciana) | `cv` | 10 → 1 |
| `PESO` | Ponderación con ajuste por Estudios | — | `peso` | Sin cambios (España) |
| `PESOCCAA` | Ponderación autonómica | media = 1 en cada CCAA | `peso_ccaa` | Sin cambios (Comunitat Valenciana) |

Variables adicionales que arma `src/03_load_cis.py` (`data/interim/cis3490.parquet`):

| Armonizada | Origen | Recodificación |
|---|---|---|
| `afiliado_activo` | `ASOCIACIONES_2` | 1 → 1; 2, 3, 4 → 0 (pertenece y participa activamente) |
| `afiliacion3` | `ASOCIACIONES_2` | 1, 2 Actual · 3 Antes · 4 Nunca |
| `estudios4` | `ESTUDIOS` | 1 Sin estudios y 2 Primaria → Primarios · 3, 4 Secundaria → Secundarios · 5 F.P. → FP · 6 Superiores → Universitarios · 7 Otros, 9 N.C. → NaN |
| `grupo_edad`, `edad2` | `EDAD` | 18–34 · 35–44 · 45–54 · 55–64; 18–44 / 45–64 |
| `trabaja`, `asalariado` | `SITLAB`, `RELALAB` | `SITLAB` = 1; y además `RELALAB` = 1 |
| `ocupacion_cno1` | `OCU` | 1–10 (CNO-11 a 1 dígito); 11 «Otra», 99 y 0 → NaN |
| `ccaa`, `cv` | `CCAA` | Nombre de la comunidad; `CCAA` = 10 |
| `peso`, `peso_ccaa` | `PESO`, `PESOCCAA` | Sin cambios |

| `motivo_pertenencia`, `motivo_pertenencia_pasada`, `motivo_abandono` | `ASOCIAPARTI_2`, `ASOCIAPASADO_2`, `ASOCIANOPAR_2` | Etiqueta literal del CIS; 0 N.P., 98 N.S. y 99 N.C. → NaN |
| `voto_2023` | `RECUVOTOG` | PSOE · Sumar · Nacionalistas y regionalistas (ERC, Junts, BNG, PNV, Bildu, CCa, UPN) · PP · Vox · Otros, blanco y nulo; N.R. y N.C. → NaN |
| `voto_participo` | `PARTICIPACIONG` | 1 Votó → 1; 2 No votó → 0; sin derecho, N.R. y N.C. → NaN |
| `ideologia_1_10` | `ESCIDEOL` | 1 izquierda – 10 derecha; 98 y 99 → NaN |
| `clase_subjetiva` | `CLASESOCIAL` | Alta o media-alta (1, 2) · Media-media (3) · Media-baja (4) · Trabajadora (5, 8 proletariado) · Baja o pobre (6, 7, 12); el resto de respuestas espontáneas («gente común», «los de abajo», no cree en las clases…) → NaN |
| `fin_de_mes_dificil` | `FINMES` | 4, 5 (difícil, muy difícil) → 1; 1–3 → 0 |

El 3490 **no tiene** tipo de contrato, jornada ni sector público/privado.

**Comparabilidad con la ESS.** La pregunta del CIS es sobre pertenencia a «un sindicato» dentro de una batería de asociaciones; la de la ESS es sobre «trade union or similar organisation». Además, el universo del CIS empieza a los 18 años.

## Serie CIS (`cis_serie.parquet`)

Script `src/cis_serie/01_armonizar.py`. Inventario de origen en [cis_serie_inventario.md](../output/tablas/cis_serie_inventario.md).

| Concepto | 3005 | 3195 | 3135 | 3462 | 3506 | 3490 | 3436 |
|---|---|---|---|---|---|---|---|
| Serie | A1 | A1 | B | A2 | A2 | B | C |
| Afiliación | `P1102` | `P1102` | `P88` | `UNION_1` | `UNION_1` | `ASOCIACIONES_2` | `P1A_13` |
| Actual | 1, 2 | 1, 2 | 1 | 1 | 1 | 1, 2 | — |
| Pasado | 3, 4 | 3, 4 | 2 | 2 | 2 | 3 | (1 = alguna vez) |
| Nunca | 5 | 5 | 3 | 3 | 3 | 4 | vacío o 2 |
| Peso | ninguno | ninguno | `PESO2` | `PESOFIN` | `PESOFIN` | `PESO` | `PESO` |
| Sexo / edad | `P29` / `P30` | `P28` / `P29` | `P66` / `EDAD` | `SEXO` / `EDAD` | `SEXO` / `EDAD` | `SEXO` / `EDAD` | `SEXO` / `EDAD` |
| Trabaja | `P41` = 1 | `P36` = 1 | `P79` = 1 | `SITLAB` = 1 | `SITLAB` = 1 | `SITLAB` = 1 | `SITLAB` = 1 |
| Asalariado | `P43` = 1, 2 | `P38` = 1, 2 | `P76` = 1, 2 | `EMPREL` = 1 | `EMPREL` = 1 | `RELALAB` = 1 | `RELALAB` = 1 |
| Estudios | `ESTUDIOS` | `ESTUDIOS` | `ESTUDIOS` | `ESTUDIOS` | `ESTUDIOS` | `ESTUDIOS` | `ESTUDIOS` |
| Ocupación | `OCUPA11` | `OCUMAR11` | `OCUMAR11` | `OCUPAISCO08` | `OCUPAISCO08` | `OCU` | `CNO11` |
| Contrato | `P43` | `P38` | `P76` | — | — | — | — |
| Sector | `P43A` | `P38A` | `P76B` | `TYPORG1` | `TYPORG` | — | — |
| Horas | — | — | `P74` | `WRKHRS` | `WRKHRS` | — | — |

Variables armonizadas:

| Variable | Definición |
|---|---|
| `afiliado_actual` | 1 actual, 0 pasado o nunca; N.C. queda perdido. No existe en 3436 |
| `afiliado_alguna_vez` | 1 actual o pasado, 0 nunca. En 3436, 1 si menciona «Sindicatos» en `P1A` |
| `grupo_edad` | 18-24, 25-34, 35-44, 45-54, 55-64, 65+ |
| `estudios4` | Hasta primaria (sin estudios y primaria) · Secundaria 1ª etapa · Secundaria 2ª etapa y FP (incluye «cualificación profesional») · Superiores. «Otros» y N.C. quedan perdidos |
| `ocupacion4` | Gran grupo CNO-11 o CIUO-08: Directivos y profesionales (1-2) · Técnicos y administrativos (3-4) · Servicios y comercio (5) · Manuales (6-9). Militares, inclasificables y N.C. quedan perdidos |
| `situacion` | Asalariado ocupado · Cuenta propia ocupado · Parado · Jubilado · Estudiante · Otra. En prácticas o becarios (3135, 3462, 3506) van a «Otra» |
| `contrato` | Indefinido (asalariado fijo) · Temporal (eventual o interino) |
| `sector` | Público (Administración o empresa pública) · Privado (empresa privada, sin fines de lucro, servicio doméstico) |
| `jornada` | Completa (30 horas o más) · Parcial (menos de 30), el mismo corte que la ESS |
| `u_asal` | Universo principal: asalariado ocupado de 18 a 64 años |
| `cv` | `CCAA` = 10 |

## ISSP

No se ha abierto ningún fichero (ver [decisiones.md](decisiones.md)). No hay nombres de variables verificados.
