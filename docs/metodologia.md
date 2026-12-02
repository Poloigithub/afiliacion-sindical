# Metodología

[← README](../README.md) · [Variables](variables.md) · [Validación](validacion.md) · [Decisiones](decisiones.md)

*Actualizado el 2026-12-01. Lo marcado como **provisional** está aplicado en los scripts de `src/exploracion/`, pero aún no se ha cerrado como criterio del pipeline.*

## Universo

| Fuente | Definición (provisional) | Motivo |
|---|---|---|
| ESS | Trabajo remunerado en los últimos 7 días (`pdwrk` = 1), asalariado (`emplrel` = 1) y edad 16–64 (`agea`) | Es el «asalariados de 16 a 64» del planteamiento. `emplrel` se refiere al empleo actual *o al último*, así que hace falta `pdwrk` para quedarse con los ocupados |
| CIS 3490 | Trabaja (`SITLAB` = 1), asalariado (`RELALAB` = 1) y edad 18–64 | La muestra del CIS empieza a los 18 años |
| ISSP | No aplicado | Bloqueado (ver [decisiones](decisiones.md)) |

**Universos implementados en el paso 4** (`src/04_tasas.py`):
- **U1, asalariados ocupados de 16 a 64 años:** el universo del planteamiento.
- **U2, asalariados actuales o pasados de 16 años o más** (`emplrel` = 1): la mejor aproximación a las tasas publicadas por Martín Artiles (ver [validacion.md](validacion.md#universo-de-martín-artiles-hipótesis)).

**Pendiente:** comprobar qué universo usa Funcas. Puede ser toda la población, los ocupados, los asalariados con otra franja de edad o los afiliados para la tipología. Hay que ajustar la réplica a cada estudio y documentar la diferencia.

## Afiliación

- **ESS**: afiliado = `mbtru` = 1 («Yes, currently»). Los antiguos afiliados (2) cuentan como no afiliados.
- **CIS 3490**: afiliado = `ASOCIACIONES_2` ∈ {1, 2}, es decir, pertenece, participe o no.

## Ponderación

- **ESS**: `pspwght`, el peso de post-estratificación que incluye el de diseño. Es el peso recomendado por ESS ERIC para estimaciones de un solo país. `pweight` es constante dentro de cada país y ronda, así que no cambia las tasas de España. Al agregar rondas con `pspwght`, cada ronda pesa según su tamaño muestral y no según la población de cada año.
- **CIS 3490**: `PESO` para el total de España y `PESOCCAA` para la Comunitat Valenciana, como indica la ficha técnica. `PESO` ajusta por estudios y reduce mucho el n efectivo: 456 sobre 1.276 asalariados.

## Tasas e intervalos

- Tasa = media ponderada del indicador de afiliado, excluidos los perdidos.
- **IC 95 %**: intervalo de Wilson calculado con el **n efectivo de Kish**, n_ef = (Σw)² / Σw². Tiene en cuenta la pérdida de precisión por la variación de los pesos, pero **no** el efecto del diseño muestral (conglomerados y estratos). La ESS publica variables de diseño (`psu`, `stratum`) desde ciertas rondas; se valorará usarlas.
- Cada celda lleva el **n sin ponderar** y se marca **n < 100** cuando procede.
- **Jornada parcial**: `wkhtot` < 30 horas. `wkhtot` incluye las horas extra, así que puede clasificar como jornada completa a quien tiene un contrato a tiempo parcial con horas extra.

## Comunitat Valenciana

- **ESS**: se agregan las rondas 3–11, sin la 6 (no tiene afiliación para España). Las rondas 1–2 no tienen variable regional. La Comunitat Valenciana aporta entre 65 y 91 asalariados por ronda, así que **ninguna ronda sirve por sí sola**. Se presenta el agregado total y por periodos (2006–2010, 2014–2018 y 2020–2023), con aviso en las celdas de menos de 100 casos.
- **CIS 3490**: estimación transversal de diciembre de 2024 con `PESOCCAA` (y `PESO` para España). Son 163 asalariados valencianos: solo da para la tasa global. Los grupos (sexo, edad, estudios) se calculan, pero todos tienen n < 100.
- **Implementación:** `src/03_load_cis.py` carga el CIS y `src/06_cv.py` calcula las tasas ([cv_tasas.csv](../output/tablas/cv_tasas.csv)). Sustituyen a los scripts provisionales de `src/exploracion/`.
- No se combinan las dos fuentes en una sola cifra, porque difieren en pregunta, modo y universo (ver [validacion.md](validacion.md)).

## Tipología (MCA + Ward)

Implementada en `src/05_tipologia.py`.

| | Réplica | Variante |
|---|---|---|
| Casos | Afiliados actuales (`mbtru` = 1) de 16 años o más | Afiliados actuales asalariados (`emplrel` = 1) de 16 a 64 años |
| Variables activas | Tipo de organización, tamaño del establecimiento, deciles de ingresos, percepción de ingresos y estudios (4 categorías): las 5 del artículo | Ocupación (ISCO a 1 dígito agrupada en 5), estudios, sector, contrato, edad y sexo: las del planteamiento |
| Ilustrativas | Sexo, edad | Tamaño, percepción de ingresos |
| n (2002–2020 / 2002–2023) | 1.528 / 1.704 | 1.359 / 1.505 |

**Procedimiento común:**
- **Matriz indicadora** de las variables activas.
- **Perdidos pasivos:** un caso sin dato en una variable no activa ninguna de sus columnas, pero sigue en el análisis. Así lo sugiere la «N filtrada 1532» del artículo, que coincide con los 1.528 afiliados de 2002–2020. Con casos completos quedarían 863.
- **MCA** con `prince` (`engine="scipy"`, SVD exacta). El motor aleatorizado por defecto daba una segunda dimensión ligeramente distinta según el número de componentes, y Ward amplificaba esa diferencia.
- **Ward** (`scipy`) sobre las coordenadas de los individuos en las **2 primeras dimensiones**, como el artículo.
- **Sin ponderar**, como es habitual en el análisis geométrico de datos. Los tamaños de los clústeres se dan también ponderados con `pspwght`; varían menos de 3 puntos.
- **Dos periodos:** rondas 1–10 (réplica, 2002–2020) y 1–11 (actualización, hasta 2023).

### Elección de k

Se prueba k = 3, 4 y 5 ([tipologia_k.csv](../output/tablas/tipologia_k.csv)). **Ningún criterio da un óptimo claro:**

| Réplica | k = 3 | k = 4 | k = 5 |
|---|---|---|---|
| Silueta 2002–2020 | 0,389 | 0,365 | 0,390 |
| Silueta 2002–2023 | 0,446 | 0,412 | 0,377 |
| Calinski-Harabasz 2002–2020 | 1.197 | 1.315 | 1.329 |

**Se elige k = 4** por tres razones:
1. Es el número del artículo, así que permite comparar clase a clase.
2. Las cuatro clases son interpretables y ninguna baja del 10 %.
3. En 2002–2023 separa las cuatro clases que describe Martín Artiles.

Las soluciones k = 3 y k = 5 se guardan igualmente. Con k = 3 en 2002–2023, la clase trabajadora tradicional reúne el 50,6 %, casi el 51 % publicado, pero la clase baja de servicios desaparece. Con k = 5 aparece una «clase media de pequeña empresa» (9 %).

### Nombre de los clústeres

Los números de Ward son arbitrarios. En la réplica, el nombre se asigna con reglas explícitas que traducen la descripción del artículo (p. 48), aplicadas por este orden sobre los % de casos válidos del clúster:

| Regla | Nombre |
|---|---|
| Universitarios ≥ 50 % y AAPP + sanidad/educación ≥ 40 % | Clase media funcionarial |
| Universitarios ≥ 50 % | Clase media de pequeña empresa |
| Autónomos ≥ 40 % | Precariado |
| < 10 empleados ≥ 30 % e ingresos «difíciles» o «muy difíciles» ≥ 25 % | Clase baja de servicios (con «y precariado» si además autónomos ≥ 20 %) |
| Universitarios ≥ 25 % o ingresos «confortables» ≥ 30 % | Clase intermedia |
| Resto | Clase trabajadora tradicional |

En la variante, el nombre son las dos categorías más sobrerrepresentadas del clúster (al menos el 40 % del clúster y mayor proporción que en el total).

### Lo que hace Martín Artiles (2023), según el artículo

- **Casos:** afiliados, con «N filtrada 1532» sobre un «N total 15.207» (tabla 5). El gráfico 4 da N = 14.099. Incluye autónomos y parados, así que no se limita a los asalariados.
- **Variables activas (5):**
  1. tipo de organización: AAPP, sanidad y educación, empresa pública, empresa privada, autónomo (`tporgwk`, solo desde 2008);
  2. tamaño del establecimiento (`estsz`);
  3. ingresos del hogar en deciles (`hinctnta`, solo desde 2008);
  4. percepción subjetiva de los ingresos (`hincfel`);
  5. nivel de estudios en 4 categorías (primarios, secundarios, FP, universitarios).
- **Variables ilustrativas:** sexo, edad, autoposicionamiento izquierda-derecha, igualitarismo, voto, satisfacción con la democracia y religiosidad.
- **Dimensiones:** retiene 2 («varianza explicada 81 %»). La dimensión 1 la discrimina sobre todo el nivel de estudios y la 2 la percepción de ingresos (tabla 4).
- **Clústeres:** Ward con **4** grupos (clase trabajadora tradicional 51 %, media funcionarial 27 %, clase baja de servicios 20 %, precariado 3 %). El artículo no explica el criterio para elegir 4.
- **Aún no sabemos:** el peso que usa, cómo agrega las rondas 2002–2006 (no tienen `tporgwk` ni deciles de ingresos) y qué hace con 2012.

**Diferencia con el planteamiento del proyecto.** El plan proponía como variables activas clase u ocupación, estudios, sector, contrato, edad y sexo. Martín Artiles deja la edad y el sexo como ilustrativas, no usa ni contrato ni ocupación ISCO, y sí usa el tamaño de empresa y los ingresos. Una réplica fiel tiene que usar sus cinco variables. La versión del plan sería una variante propia.

**Problemas conocidos para la réplica:**
- España no tiene `mbtru` en 2012.
- 2020 es autocumplimentado.
- La ocupación pasa de ISCO-88 a ISCO-08.

## Diferencias con los estudios originales

| Estudio | Diferencia | Por qué |
|---|---|---|
| Funcas (ISSP 2022–2024) | No se replica por ahora | Las condiciones de GESIS prohíben procesar los datos con IA |
| Martín Artiles (ESS 2002–2020) | Universo de las tasas no explicitado. La hipótesis es asalariados actuales o pasados (ver [validacion.md](validacion.md#universo-de-martín-artiles-hipótesis)) | El artículo solo dice «personas de más de 16 años» |
| Martín Artiles: tipología | Se estiman dos versiones: la réplica con las 5 variables del artículo y una variante con las del planteamiento. La réplica no reproduce el reparto publicado (ver [validacion.md](validacion.md)) | Variables, codificación de estudios, tratamiento de perdidos y peso del artículo no están documentados del todo |
