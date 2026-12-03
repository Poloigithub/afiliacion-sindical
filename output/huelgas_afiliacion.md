# Afiliación sindical, mujeres y huelga en España: cinco hipótesis

[← Informe](informe.md) · [Metodología](../docs/metodologia.md#cruce-con-las-huelgas) · Repositorio de huelgas: <https://github.com/Poloigithub/huelgas-2026>

*Elaborado por @poloi usando Claude Opus 5.5 · 3 de diciembre de 2026.*

Este documento cruza dos proyectos:

- **Afiliación sindical:** ESS 2002-2023 y serie del CIS 2013-2025 (este repositorio).
- **Huelgas:** Ministerio de Trabajo y Seguridad Social, 1982-2026, tomadas del repositorio `huelgas-2026`.

La pregunta: ¿hay relación entre la tasa de afiliación, el papel creciente de las mujeres y la huelga?

Las hipótesis se formularon antes de calcular nada y se contrastan todas, salgan como salgan. Script: `src/cruce_huelgas/cruce.py` (y `graficos.py`).

## Resumen

| | Hipótesis | Resultado |
|---|---|---|
| **H1** | Los años con más afiliación son los de más huelga | **No se cumple.** La relación es incluso negativa, pero probablemente por un cambio en la estadística de huelgas |
| **H2** | Las mujeres pesan más entre quienes hacen huelga que entre los afiliados y los asalariados | **En parte.** Sobre todo en 2023, 2025 y 2026, y en las huelgas generales del 8M |
| **H3** | Esa sobrerrepresentación se debe a los sectores donde trabajan las mujeres | **Sí, en buena parte.** La actividad de quienes paran explica 2024-2026 casi por completo; las huelgas generales feministas, no |
| **H4** | Las actividades con más afiliación hacen más huelga, y las feminizadas también | **Sí para la afiliación** (ρ = 0,78), **no para la feminización** (ρ = −0,08) |
| **H5** | Las comunidades con más afiliación hacen más huelga | **No se cumple** (ρ = 0,27, no significativo) |

**En una frase:** la afiliación y la huelga van juntas **entre sectores**, pero no a lo largo del tiempo ni entre comunidades. Las mujeres hacen hoy más huelga porque trabajan en las actividades muy sindicalizadas que más paran (educación, sanidad, servicios sociales), no porque se afilien más que los hombres: su tasa de afiliación es igual. La excepción son las huelgas generales feministas del 8M.

## Cómo se ha medido

- **Afiliación sindical:** % de asalariados ocupados de 16 a 64 años afiliados ahora a un sindicato (ESS, peso `pspwght`). Para el % de mujeres entre los afiliados de 2024-2025 se usa el CIS, serie A2 (estudios 3462 y 3506, peso `PESOFIN`). La actividad de cada persona sale de la variable `nacer2` de la ESS (CNAE a 2 dígitos, rondas 7-11, 2014-2023), agrupada en los 16 grupos del repositorio de huelgas.
- **Huelga:**
  - Estadística de conflictos (huelgas ordinarias, 1982-2025).
  - Afiliados a la Seguridad Social en huelga (2018-2026), por sexo, ámbito (empresa, sector o general), gran sector, actividad y comunidad.
  - Tasas por 1.000 afiliados por cuenta ajena, calculadas en `huelgas-2026` y calibradas con las oficiales de 2026.
- **Pruebas:** correlación de rangos de Spearman con p-valor por permutación (9.999 permutaciones). Con 10-17 observaciones solo se detectan relaciones fuertes: «no significativo» no quiere decir «no hay relación».
- **Son correlaciones agregadas** (años, actividades, comunidades), no datos de las mismas personas. Ninguna encuesta dice a la vez si alguien está afiliado y si ha hecho huelga.

## H1 · En el tiempo: más afiliación no trae más huelga

![Afiliación y huelga por año](graficos/hu_tiempo.png)

La afiliación de la ESS se mueve poco, entre el 13,5 % y el 21 %. La huelga, en cambio, cambia mucho de un año a otro: en 2004 hubo 4,5 millones de jornadas en huelgas ordinarias y en 2016, 0,4.

| Medida de huelga (años de la ESS) | ρ | p |
|---|---|---|
| Número de huelgas | −0,24 | 0,50 |
| Participantes en huelgas ordinarias | −0,66 | 0,04 |
| Jornadas en huelgas ordinarias | −0,76 | 0,01 |
| Jornadas, sin 2020 (cuestionario autocumplimentado) | −0,73 | 0,03 |

**La relación es negativa, no positiva.** Tiene dos explicaciones probables, ninguna causal:
- la afiliación declarada sube algo desde 2010 mientras las huelgas ordinarias bajan;
- desde 2017 la estadística de conflictos excluye las huelgas de sector estatales, lo que rebaja los años recientes.

Con la Seguridad Social, que sí las incluye, solo coinciden cinco años: 2014, 2016, 2018, 2020 y 2023. En 2023 hay la afiliación más baja (15,8 %) y la huelga más alta (1,3 participantes por 100 afiliados). Con 10 puntos y estos cambios de fuente, **la conclusión prudente es que el nivel de afiliación no explica cuánta huelga hay cada año.** La huelga depende más de lo que se negocia (convenios, reformas, conflictos del sector público).

Tabla: [hu_h1_tiempo](tablas/hu_h1_tiempo.md).

## H2 · Mujeres: pesan más en la huelga desde 2023

![Mujeres en la huelga, la afiliación y el empleo](graficos/hu_mujeres.png)

| Año | % mujeres entre huelguistas (huelgas ordinarias) | % mujeres en huelgas generales | % mujeres entre asalariados (SS) | % mujeres entre afiliados sindicales |
|---|---|---|---|---|
| 2018 | 51,6 | 78,5 | 48,5 | 45,9 (ESS) |
| 2019 | 40,3 | 71,7 | 48,6 | — |
| 2020 | 53,7 | 45,2 | 48,8 | 48,0 (ESS) |
| 2021 | 51,0 | 82,2 | 48,8 | — |
| 2022 | 48,7 | 80,0 | 48,9 | — |
| 2023 | 58,2 | 65,4 | 49,1 | 54,1 (ESS) |
| 2024 | 48,9 | 68,9 | 49,2 | 54,5 (CIS) |
| 2025 | 56,0 | 55,6 | 49,2 | 45,9 (CIS) |
| 2026 (ene.-oct.) | **64,1** | 47,6 | 49,1 | — |

- **En las huelgas ordinarias** las mujeres están por encima de su peso en el empleo en 6 de los 9 años, y claramente en 2023, 2025 y 2026. En 2026, por cada 100 afiliadas a la Seguridad Social hubo 3,6 participaciones en huelga, frente a 1,9 por cada 100 hombres.
- **En las huelgas generales** son mayoría casi todos los años: las del 8M de 2018 y 2019 fueron huelgas feministas.
- **Entre los afiliados sindicales** son entre el 46 % y el 55 %, según el año y la encuesta, cerca de su peso en el empleo. **Se afilian igual que los hombres** (ESS 2023: 17,4 % frente a 14,3 %; CIS 2024: 26,5 % frente a 20,0 %; CIS 2025: 18,7 % frente a 20,2 %; ninguna diferencia significativa).

Por tanto, desde 2023 las mujeres pesan más en la huelga que en la afiliación, y en 2026 la diferencia es grande. No es que se afilien más: hay que buscar la explicación en otro sitio (H3).

Tabla: [hu_h2_mujeres](tablas/hu_h2_mujeres.md).

## H3 · Es la actividad, salvo en el 8M

**Por gran sector.** Se toman los años sin grandes huelgas generales (2021, 2022 y 2024, cuando son menos del 10 % de los participantes). Si en cada sector las mujeres hicieran huelga en la misma proporción en que trabajan en él, serían el **50,1 %** de los huelguistas; son el **51,2 %**. El sector lo explica casi todo. Dentro de los servicios, las mujeres son el 59 % de los huelguistas, el 56 % de los asalariados y el 55 % de los afiliados sindicales. Su tasa de afiliación es igual a la de los hombres (20,1 % frente a 20,8 %).

**Por actividad y año.** Se calcula el % de mujeres que cabría esperar entre los huelguistas según en qué actividades se ha parado. Se usan los huelguistas de cada grupo de actividad (Seguridad Social) y el % de mujeres de cada grupo (ESS):

| Año | % mujeres entre huelguistas (todas las huelgas) | Esperado según la actividad | Diferencia | % de huelga general |
|---|---|---|---|---|
| 2019 | 64,6 | 48,3 | **+16,3** | 77 |
| 2020 | 50,2 | 47,1 | +3,1 | 42 |
| 2021 | 53,5 | 45,4 | +8,1 | 7 |
| 2022 | 50,4 | 42,8 | +7,6 | 5 |
| 2023 | 59,7 | 53,6 | +6,1 | 19 |
| 2024 | 50,2 | 49,3 | +0,9 | 6 |
| 2025 | 55,9 | 56,8 | −0,9 | 23 |
| 2026 | 61,6 | 57,8 | +3,8 | 13 |

- **2024-2026: la actividad lo explica casi todo.** El aumento de mujeres en la huelga coincide con que paran la educación (67 % de mujeres), la sanidad (76 %) y los servicios sociales (89 %).
- **2019 (8M): no lo explica.** Las mujeres pararon en todas las actividades. Fue una huelga *de mujeres*, no de un sector.
- **2021-2022: queda una diferencia de unos 8 puntos** que la actividad no explica. Puede ser real (dentro de cada actividad, las mujeres pararon más) o venir de los datos: el % de mujeres por actividad sale de una muestra de la ESS de 2014-2023, no del registro de la Seguridad Social.

Tablas: [hu_h3_sector](tablas/hu_h3_sector.md), [hu_h3_sector_anual](tablas/hu_h3_sector_anual.md).

## H4 · Entre actividades: donde hay sindicato, hay huelga

![Afiliación y huelga por actividad](graficos/hu_actividad.png)

| Prueba (15 actividades) | ρ con jornadas por 1.000 | p | ρ con participantes por 100 | p |
|---|---|---|---|---|
| Afiliación sindical | **0,78** | 0,002 | **0,81** | < 0,001 |
| % de mujeres | −0,08 | 0,79 | 0,04 | 0,89 |
| % de mujeres, a igual afiliación (parcial) | −0,25 | 0,37 | −0,01 | 0,98 |
| Afiliación, a igual % de mujeres (parcial) | 0,81 | 0,001 | 0,83 | < 0,001 |
| % de sector público | 0,29 | 0,28 | 0,37 | 0,16 |
| Afiliación, a igual % de sector público (parcial) | 0,80 | 0,001 | 0,79 | 0,001 |

- **La afiliación es lo que más se asocia con la huelga.** La relación aguanta aunque se tenga en cuenta el peso del sector público.
- **La feminización, por sí sola, no.** Hay actividades muy feminizadas con mucha afiliación y mucha huelga: sanidad (34 % de afiliación), educación (25 %) y residencias (23 %). Y otras igual de feminizadas con poca afiliación y casi ninguna huelga: hostelería (7 %), comercio (12 %) y cultura (12 %). Entre actividades, el % de mujeres y la afiliación no van juntos (ρ = 0,14).
- **Excepción:** el metal hace la mayor huelga por afiliado (183 jornadas por 1.000) con una afiliación media (22 %).

Tabla: [hu_h4_actividad](tablas/hu_h4_actividad.md).

## H5 · Entre comunidades: la afiliación no predice la huelga

![Afiliación y huelga por comunidad](graficos/hu_territorio.png)

ρ = 0,27 (p = 0,29) con las 17 comunidades; 0,05 (p = 0,89) con las 11 que tienen al menos 100 asalariados en la ESS.

El País Vasco (afiliación del 21 %, 211 jornadas por 1.000) hace entre 4 y 20 veces más huelga que otras comunidades con una afiliación parecida: Galicia (21 %, 50 jornadas), Asturias, Andalucía o la Comunitat Valenciana. La Comunitat Valenciana tiene una afiliación media (19 %) y una de las tasas de huelga más bajas (11 jornadas por 1.000).

Lo que separa a las comunidades no es cuánta gente está afiliada. Pueden influir la estructura de la negociación colectiva o qué sindicatos hay en cada sitio, pero eso no se ha comprobado aquí.

Tabla: [hu_h5_territorio](tablas/hu_h5_territorio.md).

## Límites

- **Datos agregados.** Que las actividades con más afiliación hagan más huelga no prueba que los afiliados sean quienes paran.
- **Periodos distintos.** La afiliación por actividad y por comunidad es de 2014-2023 (ESS agregada); las tasas de huelga, de 2019-2025.
- **Muestras pequeñas.** Hay 10 años, 15 actividades y 17 comunidades. Algunas comunidades tienen menos de 100 asalariados en la ESS (marcadas).
- **La ESS pregunta por «sindicato u organización similar».** En 2020 el cuestionario fue autocumplimentado.
- **La Seguridad Social no incluye a los funcionarios de Clases Pasivas.** El cruce de sexo por sector incluye las huelgas generales, que no se pueden separar en ese cruce.
- **Los datos de 2026 son provisionales** (enero-octubre).
- **El % de mujeres por actividad sale de la ESS**, una muestra con error, no del registro de la Seguridad Social.

## Tablas

[hu_pruebas](tablas/hu_pruebas.md) (todas las pruebas) · [hu_h1_tiempo](tablas/hu_h1_tiempo.md) · [hu_h2_mujeres](tablas/hu_h2_mujeres.md) · [hu_h3_sector](tablas/hu_h3_sector.md) · [hu_h3_sector_anual](tablas/hu_h3_sector_anual.md) · [hu_h4_actividad](tablas/hu_h4_actividad.md) · [hu_h5_territorio](tablas/hu_h5_territorio.md)
