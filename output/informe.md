# Informe: perfil de la afiliación sindical en España

[← README](../README.md) · [Metodología](../docs/metodologia.md) · [Validación](../docs/validacion.md)

> **Estado (2026-12-02).** Informe completo con los datos disponibles. Hechos: pasos 1 (ESS), 3 (CIS), 4 (tasas), 5 (tipología) y 6 (Comunitat Valenciana). Bloqueado: paso 2 (ISSP).

## 1. Metodología breve

- **Fuentes:**
  - **ESS**, rondas 1–11 (2002–2023), 21.296 entrevistas en España. En 2020 se usa el fichero autocumplimentado, porque España no está en el cara a cara.
  - **CIS 3490**, «Participación política» (diciembre de 2024), 2.562 entrevistas, 312 de ellas en la Comunitat Valenciana.
  - **ISSP:** no se usa, porque las condiciones de GESIS prohíben procesar sus datos con IA ([fuentes](../docs/fuentes.md)).
- **Afiliado:** quien declara estar afiliado ahora. En la ESS es `mbtru` = 1, «sindicato u organización similar». En el CIS es pertenecer a un sindicato, participe o no.
- **Universos:**
  - **U1, asalariados ocupados de 16 a 64 años:** el del planteamiento.
  - **U2, asalariados actuales o pasados de 16 años o más:** la mejor aproximación a las tasas de Martín Artiles.
  - **CIS:** asalariados de 18 a 64 años, porque su muestra empieza a los 18.
- **Tasas:** ponderadas. ESS con `pspwght`; CIS con `PESO` para España y `PESOCCAA` para la Comunitat Valenciana. IC 95 % de Wilson con n efectivo de Kish, n sin ponderar en cada celda y aviso cuando n < 100.
- **Tipología:** MCA (2 dimensiones) y clúster de Ward sobre los afiliados actuales, con los datos que faltan en modo pasivo y sin ponderar. Se prueba k = 3–5 y se elige k = 4. Hay dos versiones: la réplica con las 5 variables del artículo y una variante con las del planteamiento.
- **Reproducibilidad:** `./run_pipeline.sh` regenera todas las tablas y gráficos a partir de los microdatos ([README](../README.md)).

Detalle en [docs/metodologia.md](../docs/metodologia.md), [docs/variables.md](../docs/variables.md) y [docs/decisiones.md](../docs/decisiones.md).

## 2. Tasas de afiliación (ESS)

Afiliación sindical actual (`mbtru` = 1), peso `pspwght`, IC 95 % de Wilson con n efectivo de Kish. La ronda de 2012 no tiene dato para España y la de 2020 es autocumplimentada.

| Universo | Agregado 2002–2023 (sin 2012) | n | 2002 | 2023 |
|---|---|---|---|---|
| U1. Asalariados ocupados de 16 a 64 años | 16,8 % (IC 16,0–17,8) | 7.787 | 15,3 % | 15,8 % |
| U2. Asalariados actuales o pasados de 16 años o más | 11,9 % (IC 11,4–12,5) | 13.255 | 10,9 % | 11,5 % |

![Afiliación por ronda](graficos/tasas_ronda.png)

**Por ronda** ([tasas_ronda.csv](tablas/tasas_ronda.csv), [descripción](tablas/tasas_ronda.md)). En U1 la tasa se mueve entre el 13,5 % (2008) y el 21,0 % (2020, autocumplimentado), sin una tendencia clara. Los intervalos de rondas consecutivas se solapan casi siempre.

**Por grupo** (U1, agregado; [tasas_grupo.csv](tablas/tasas_grupo.csv), [descripción](tablas/tasas_grupo.md)):
- **Edad:** la afiliación sube del 4,6 % (16–24 años) al 25,1 % (55–64).
- **Sector:** el público (34,1 %) casi triplica el privado (12,0 %).
- **Contrato:** indefinidos 19,7 %, temporales 10,0 %, sin contrato 3,1 %.
- **Jornada:** completa 17,5 %, parcial 10,8 %.
- **Sexo:** hombres 17,8 %, mujeres 15,7 %.
- **Estudios:** de primarios (14,1 %) a universitarios (19,0 %).
- **Ocupación:** las tasas más altas están en operadores y montadores (22,2 %), profesionales (19,9 %) y administrativos (19,3 %).

![Afiliación por grupo](graficos/tasas_grupo.png)

## 3. Réplica de Funcas (ISSP)

*Bloqueada.* Ver [docs/decisiones.md](../docs/decisiones.md).

## 4. Tipología de afiliados (Martín Artiles)

MCA de 2 dimensiones y clúster de Ward (k = 4) sobre los afiliados actuales. Perdidos tratados en modo pasivo; sin ponderar. Método completo en [docs/metodologia.md](../docs/metodologia.md#tipología-mca--ward).

**Réplica con las 5 variables del artículo** ([tipologia_clusters.csv](tablas/tipologia_clusters.csv), [descripción](tablas/tipologia_clusters.md); perfiles en [tipologia_perfiles.csv](tablas/tipologia_perfiles.csv)):

| Clase | Martín Artiles (2023) | Réplica 2002–2020 | Actualización 2002–2023 |
|---|---|---|---|
| Clase trabajadora tradicional | 51 % | 29,5 % | 26,9 % |
| Clase intermedia | — | 35,3 % | — |
| Clase media funcionarial | 27 % | 20,8 % | 39,4 % |
| Clase baja de servicios | 20 % | 14,4 % (con el precariado) | 23,7 % |
| Precariado | 3 % | (fusionado) | 10,0 % |

![Comparación con lo publicado](graficos/tipologia_comparacion.png)

**La réplica no reproduce el reparto publicado**, aunque sí su estructura: un eje de estudios e ingresos y otro de autónomos y microempresas, una clase media funcionarial y un polo precario. Las posibles causas están en [docs/validacion.md](../docs/validacion.md#tipología-de-martín-artiles-la-réplica-no-reproduce-el-reparto). La actualización hasta 2023 dibuja un sindicalismo más de clase media funcionarial, pero el peso de 2020 (autocumplimentado, más universitarios) puede influir.

![Plano del MCA](graficos/tipologia_mca_replica.png)

**Variante con las variables del planteamiento** (asalariados afiliados de 16 a 64 años; ocupación, estudios, sector, contrato, edad y sexo). En 2002–2020 salen cuatro grupos:
- directivos y profesionales universitarios (28 %);
- manuales cualificados, sobre todo hombres (20 %);
- administrativos y de servicios con estudios secundarios (44 %);
- un grupo de temporales en administración y servicios (9 %).

La ocupación y los estudios ordenan la dimensión 1; el contrato y la edad, la 2 ([tipologia_discriminacion.csv](tablas/tipologia_discriminacion.csv)).

## 5. Comunitat Valenciana

Dos fuentes que **no se combinan**, porque difieren en pregunta, modo, universo y periodo. Cada una se compara con España en la misma encuesta ([cv_tasas.csv](tablas/cv_tasas.csv), [descripción](tablas/cv_tasas.md)).

| Fuente | Periodo | Comunitat Valenciana | n | España | n |
|---|---|---|---|---|---|
| ESS, asalariados ocupados de 16 a 64 años | 2006–2023 agregado | 18,3 % (IC 15,4–21,7) | 617 | 17,3 % (IC 16,3–18,3) | 6.490 |
| ESS | 2006–2010 | 17,3 % | 233 | 15,7 % | 2.604 |
| ESS | 2014–2018 | 19,3 % | 223 | 18,2 % | 2.194 |
| ESS | 2020–2023 | 18,5 % | 161 | 18,5 % | 1.692 |
| CIS 3490, asalariados de 18 a 64 años | Diciembre de 2024 | 25,8 % (IC 19,4–33,3) | 163 | 23,3 % (IC 19,6–27,4) | 1.276 |

![Comunitat Valenciana y España](graficos/cv_comparacion.png)

**La Comunitat Valenciana no se aparta de la media española** en ninguna de las dos fuentes: todos los intervalos se solapan. El CIS da unos 6–7 puntos más que la ESS, tanto en España como en la CV (ver [docs/validacion.md](../docs/validacion.md#cifras-provisionales-propias-sin-comparación-publicada)).

**Por grupos en la CV (ESS agregada):**
- **Sector:** el público (38,9 %, n = 110) triplica al privado (12,6 %).
- **Edad:** 45–64 años 27,0 % frente a 16–44 años 12,7 %.
- **Sexo:** hombres 21,9 %, mujeres 14,4 %.
- **Contrato:** indefinidos 21,0 %, temporales 14,5 %.

Las rondas sueltas, la jornada parcial, los menores de 25 y todos los grupos del CIS tienen menos de 100 casos y van marcados en la tabla.

## 5 bis. Análisis ampliado

Los resultados completos, con gráficos interactivos, están en la [web](https://poloigithub.github.io/afiliacion-sindical/) (código en `web/`). Las cifras salen de estas tablas:

- **Desafiliación** ([es_desafiliacion](tablas/es_desafiliacion.md)): los antiguos afiliados oscilan entre el 4 % y el 10 % de los asalariados hasta 2010, y entre el 10 % y el 13 % desde 2014.
- **Género y edad** ([es_genero_edad](tablas/es_genero_edad.md), [es_brechas_ajustadas](tablas/es_brechas_ajustadas.md)):
  - En 2002 las mujeres se afiliaban la mitad que los hombres (9,7 % frente a 18,8 %). Desde 2008 las tasas van casi parejas; en 2023, 17,4 % frente a 14,3 %, una diferencia dentro del margen de error (IC 13,9–21,5 frente a 11,0–18,4). Son el 54 % de los afiliados.
  - A igualdad de empleo la brecha de sexo no es significativa (odds ratio 0,90).
  - La de edad es grande: menos del 10 % de los menores de 35 y una de cada cuatro personas de 50 a 64.
- **Generaciones y envejecimiento** ([es_cohortes](tablas/es_cohortes.md), [es_envejecimiento](tablas/es_envejecimiento.md)): la edad media de los afiliados pasa de 42 a 48 años. A la misma edad, las generaciones jóvenes no se afilian menos que las anteriores.
- **Clase, renta y tamaño** ([es_clase_renta](tablas/es_clase_renta.md), [es_tamano](tablas/es_tamano.md)):
  - De 12,3 % entre los trabajadores no cualificados a 18,7 % entre directivos y profesionales.
  - La lógica sociocultural (enseñanza, sanidad) es la más afiliada (24,6 %).
  - De 8,2 % en centros de menos de 10 personas a 31,3 % en los de más de 500.
- **Modelo** ([es_modelo](tablas/es_modelo.md)): sector público (odds ratio 3,2), centro de menos de 10 (0,46), temporal (0,58) y menores de 25 (0,26) son los efectos más fuertes.
- **Voto** ([es_voto](tablas/es_voto.md), [cis_politica](tablas/cis_politica.md)): los afiliados votan más y más al PSOE y a Sumar, pero alrededor de un tercio votó al PP o a Vox en 2023. Ideología media en el CIS: 4,2 los afiliados frente a 5,1 quienes nunca lo han sido.
- **Participación y motivos** ([cis_politica](tablas/cis_politica.md)):
  - Un tercio de los afiliados participa activamente.
  - Se afilian para lograr más juntos (36 %) o defender sus intereses (32 %).
  - Lo dejan por circunstancias personales (32 %) o de empleo (25 %).
- **Europa** ([eu_ranking_2023](tablas/eu_ranking_2023.md), [eu_mediana](tablas/eu_mediana.md), [eu_brechas](tablas/eu_brechas.md)):
  - España es la 17.ª de 30 en 2023 (15,8 %); en 2002 era la última de 21.
  - La mediana europea cae del 29,7 % al 16,5 %.
  - La brecha de género española es nula; las de edad y sector siguen la pauta europea.

## 5 ter. Serie CIS (2013-2025)

Siete estudios del CIS con pregunta de afiliación, clasificados según su pregunta y su modo ([metodología](../docs/metodologia.md#serie-cis)). Solo forman serie los que comparten pregunta, modo y universo; los demás se publican aparte. Las cifras publicadas por el CIS se reproducen con una diferencia máxima de 0,05 puntos ([validación](../docs/validacion.md#serie-cis)).

**Afiliación actual, asalariados ocupados de 18 a 64 años** ([cis_serie_tasas](tablas/cis_serie_tasas.md), [cis_serie_tasas_b](tablas/cis_serie_tasas_b.md)):

| Serie | Estudio | Campo | Tasa | IC 95 % | n | Peso |
|---|---|---|---|---|---|---|
| A1 · batería, presencial | 3005 | nov. 2013 | 15,7 % | 13,2–18,5 | 740 | ninguno |
| A1 | 3195 | nov. 2017 | 15,0 % | 12,8–17,4 | 922 | ninguno |
| A2 · pregunta directa, autoadministrada | 3462 | may.-jul. 2024 | 23,1 % | 20,1–26,5 | 886 | `PESOFIN` |
| A2 | 3506 | mar.-may. 2025 | 19,5 % | 16,5–22,9 | 766 | `PESOFIN` |
| B (aparte) · pregunta directa, presencial | 3135 | abr.-jun. 2016 | 15,5 % | 12,9–18,5 | 679 | `PESO2` |
| B (aparte) · batería, telefónica | 3490 | dic. 2024 | 23,3 % | 19,6–27,4 | 1.276 | `PESO` |

![Serie CIS](graficos/cis_serie_tasas.png)

- **A1 es estable:** 15,7 % y 15,0 %. El 3135, presencial, da lo mismo en 2016 (15,5 %).
- **A2 da más:** 23,1 % y 19,5 %. Los intervalos de los dos años se solapan, así que la bajada de 2025 no es concluyente.
- **El salto entre A1 y A2 no se puede leer como una subida de la afiliación**: cambian a la vez la pregunta, el modo, el universo (A1 solo entrevista a españoles) y el periodo. La ESS presencial de 2023 da 15,8 %, y su ronda autocumplimentada de 2020, 21,0 %.
- **Alguna vez afiliados:** 26 % y 23 % en A1, 35 % en A2.

**Por grupos** (series agrupadas: A1 2013+2017 y A2 2024+2025; [cis_serie_grupos](tablas/cis_serie_grupos.md)):
- **Sector:** el público triplica al privado en A1 (31,1 % frente a 10,6 %) y lo duplica en A2 (35,5 % frente a 16,5 %).
- **Edad:** la tasa sube con la edad. De 55 a 64 años, 24,6 % en A1 y 32,7 % en A2. Por debajo de 25 no llega al 8 %, con menos de 100 casos.
- **Contrato** (solo A1): indefinidos 17,6 %, temporales 8,4 %.
- **Sexo:** diferencias dentro del margen de error en las dos series (A1: hombres 16,4 %, mujeres 14,1 %; A2: 20,1 % y 22,9 %).

![Grupos](graficos/cis_serie_grupos.png)

**Perfil** ([cis_serie_perfil](tablas/cis_serie_perfil.md)): el sector público reúne el 47 % de los afiliados en A1 y el 43 % en A2, frente al 23 % y el 26 % de los asalariados. Los de 55 a 64 años pasan del 19 % de los afiliados en A1 al 26 % en A2.

**Comunitat Valenciana:** solo llega a 100 asalariados en 3462 (A2): 28,5 %, con un intervalo muy amplio (19,5–39,6; n = 101). En 3490 (B), 25,8 % (n = 163). Ninguna se aparta de la media española.

## 5 quater. Afiliación, mujeres y huelga

Cruce con el repositorio de huelgas, con cinco hipótesis contrastadas: [huelgas_afiliacion.md](huelgas_afiliacion.md). Resultados:
- La afiliación y la huelga van juntas entre actividades (ρ = 0,78), no a lo largo del tiempo ni entre comunidades.
- Las mujeres pesan más en la huelga desde 2023, sobre todo por las actividades que paran (educación, sanidad y servicios sociales), no porque se afilien más.
- La excepción son las huelgas generales feministas del 8M.
- Persona a persona (CIS 3490), quien está afiliado ha hecho más huelga, igual en mujeres que en hombres. Las asalariadas pertenecen a más asociaciones que los asalariados, pero eso no las lleva a afiliarse ni a parar más.

## 6. Diferencias con los estudios originales

| Estudio | Qué se reproduce | Diferencias y por qué |
|---|---|---|
| **Martín Artiles (2023), tasas** | 2002: 10,9 % frente a 11,5 % (−0,7 puntos). 2020: 15,9 % frente a 14,4 % (+1,5). Ambas dentro del umbral de 2 puntos | El artículo no dice a qué población se refiere. El universo U2 es una hipótesis, la única que cuadra en los dos años. 2020 es autocumplimentado |
| **Martín Artiles (2023), tipología** | La estructura: un eje de estudios e ingresos y otro de autónomos y microempresas, una clase media funcionarial (21 % frente a 27 %) y un polo precario | **No reproduce el reparto 51/27/20/3.** Aparece una clase intermedia (35 %) y la baja de servicios sale fusionada con el precariado. Causas posibles: la agrupación de estudios (supuesta), los datos que faltan, el procedimiento de SPSS, las ediciones de los ficheros y la regla de corte ([validación](../docs/validacion.md#tipología-de-martín-artiles-la-réplica-no-reproduce-el-reparto)) |
| **Funcas (2026)** | Nada | Bloqueado por las condiciones de uso de GESIS. Sus cifras no están verificadas, y el ISSP 2024 español se recogió entre enero y mayo de 2026, después del informe ([validación](../docs/validacion.md#observaciones-previas)) |
| **Planteamiento del proyecto** | Tasas por edad, sexo, estudios, contrato, jornada, sector, ocupación y ronda; tipología con sus variables (variante) | El «CIS 3436 (enero 2024)» del planteamiento resultó ser un estudio de asociacionismo sin una pregunta de afiliación actual: se usa el CIS 3490. La Comunitat Valenciana con la ESS solo puede agregarse desde 2006 |

## 7. Limitaciones

- **Tamaño de muestra:** menos de 100 asalariados valencianos por ronda en la ESS y 163 en el CIS 3490.
- **Cambios entre rondas:** España no tiene afiliación en 2012 (ESS6), 2020 se hizo en modo autocumplimentado y la ocupación pasa de ISCO-88 a ISCO-08. Detalle en [docs/variables.md](../docs/variables.md#rupturas-de-serie-ess).
- **Afiliación declarada frente a registrada:** las encuestas recogen lo que dice la persona entrevistada. La ESS incluye además «organizaciones similares».
- **Fuentes no comparables entre sí:** el CIS da 6–7 puntos más que la ESS. La pregunta, el modo (telefónico con cuotas frente a cara a cara), el peso y el periodo son distintos.
- **Intervalos:** tienen en cuenta la variación de los pesos (n efectivo de Kish), pero no el diseño muestral por conglomerados y estratos, así que probablemente son algo estrechos.
- **Tipología:** depende de decisiones que el artículo no documenta, y los porcentajes cambian bastante con k y con el periodo. Debe leerse como estructura, no como cifras exactas.
