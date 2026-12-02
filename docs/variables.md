# Diccionario de variables

[← README](../README.md) · [Fuentes](fuentes.md) · [Metodología](metodologia.md)

*Actualizado el 2026-12-01. Nombres, etiquetas y códigos comprobados en los ficheros `.sav` (metadatos de `pyreadstat`) y en los codebooks. La armonización todavía no está implementada: las columnas «Nombre armonizado» y «Recodificación» describen lo previsto y lo usado en las estimaciones provisionales.*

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
| `eisced` | Highest level of education, ES - ISCED | 1–7 (ES-ISCED I a V2) · 55 Other | `estudios` | *Pendiente de decidir la agrupación.* 55 → NaN |
| `pdwrk` | Doing last 7 days: paid work | 0 Not marked · 1 Marked | — | Filtro de universo: = 1 |
| `emplrel` | Employment relation | 1 Employee · 2 Self-employed · 3 Working for own family business | — | Filtro de universo: = 1 |
| `wrkctra` | Employment contract unlimited or limited duration | 1 Unlimited · 2 Limited · 3 No contract | `contrato` | 1 Indefinido · 2 Temporal · 3 Sin contrato |
| `tporgwk` | What type of organisation work/worked for | 1 Central or local government · 2 Other public sector (such as education and health) · 3 A state owned enterprise · 4 A private firm · 5 Self employed · 6 Other | `sector` | 1–3 → Público; 4–5 → Privado; 6 → Otro |
| `wkhtot` | Total hours normally worked per week in main job overtime included | horas | `jornada` | < 30 → Parcial; ≥ 30 → Completa |
| `iscoco` / `isco08` | Occupation, ISCO-88 (com) / ISCO-08 | códigos a 4 dígitos | `isco1` | *Pendiente*: primer dígito y paso de ISCO-88 a un esquema común con ISCO-08 |
| `regioaes` | Region, Spain | 11–70 (52 = Comunidad Valenciana, comprobado en las etiquetas de R3 y R4) | `cv` | 52 → 1 |
| `region` | Region | NUTS2 `ES11`…`ES70` | `cv` | `ES52` → 1 |
| `pspwght` | Post-stratification weight including design weight | media ≈ 1 por país | `peso` | Sin cambios |
| `pweight` | Population size weight (must be combined with dweight or pspwght) | constante por país y ronda | — | Solo para comparar entre países |
| `anweight` | Analysis weight | = `pspwght` × `pweight` | — | No se usa en estimaciones de un solo país |

### Rupturas de serie (ESS)

1. **Afiliación en R6 (2012).** `mbtru` está vacía (sistema) en los 1.889 casos de España, aunque el resto de países la tienen. Se comprobó también leyendo los perdidos de usuario. El codebook de la ronda no lo explica, así que hay que mirar la documentación nacional (*country deviations*). La serie española tiene un hueco en 2012.
2. **R10 (2020): modo autocumplimentado.** España está solo en `ESS10SCe03_2`. Respecto a otras rondas, sube mucho la proporción de universitarios (`eisced` 6–7: 803 de 2.283) y la no respuesta en `mbtru` (123 casos, frente a menos de 25 en las demás rondas). Hay que tratarla como ruptura de modo.
3. **Ocupación.** ISCO-88 (`iscoco`) en R1–R5 e ISCO-08 (`isco08`) en R6–R11. A un dígito los grandes grupos son comparables con cautelas. Para una clase social a partir de ocupaciones detalladas hay que armonizar las dos clasificaciones.
4. **Contrato.** `wrkctra` no existe en R1 (2002).
5. **Sector público/privado.** `tporgwk` no existe en R1–R3 (2002–2006). Pendiente de ver cómo lo resolvió Martín Artiles.
6. **Región.** No hay variable regional en R1–R2. R3–R4 usan un código numérico (`regioaes`) y R5–R11 NUTS2 (`region`).
7. **`anweight`.** No existe en R2–R3. Si hiciera falta, se reconstruye como `pspwght × pweight`.
8. **`eisced` = 55 («Other»).** Aparece en R5, R6 y R9 (de 1 a 8 casos) y se trata como perdido.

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

El 3490 **no tiene** tipo de contrato, jornada ni sector público/privado.

**Comparabilidad con la ESS.** La pregunta del CIS es sobre pertenencia a «un sindicato» dentro de una batería de asociaciones; la de la ESS es sobre «trade union or similar organisation». Además, el universo del CIS empieza a los 18 años.

## ISSP

No se ha abierto ningún fichero (ver [decisiones.md](decisiones.md)). No hay nombres de variables verificados.
