# Metodología

[← README](../README.md) · [Variables](variables.md) · [Validación](validacion.md) · [Decisiones](decisiones.md)

*Actualizado el 2026-12-01. Lo marcado como **provisional** está aplicado en los scripts de `src/exploracion/`, pero aún no se ha cerrado como criterio del pipeline.*

## Universo

| Fuente | Definición (provisional) | Motivo |
|---|---|---|
| ESS | Trabajo remunerado en los últimos 7 días (`pdwrk` = 1), asalariado (`emplrel` = 1) y edad 16–64 (`agea`) | Es el «asalariados de 16 a 64» del planteamiento. `emplrel` se refiere al empleo actual *o al último*, así que hace falta `pdwrk` para quedarse con los ocupados |
| CIS 3490 | Trabaja (`SITLAB` = 1), asalariado (`RELALAB` = 1) y edad 18–64 | La muestra del CIS empieza a los 18 años |
| ISSP | No aplicado | Bloqueado (ver [decisiones](decisiones.md)) |

**Pendiente:** comprobar qué universo usan Martín Artiles (2023) y Funcas. Puede ser toda la población, los ocupados, los asalariados con otra franja de edad o los afiliados para la tipología. Hay que ajustar la réplica a cada estudio y documentar la diferencia.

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
- **CIS 3490**: estimación transversal de diciembre de 2024 con `PESOCCAA`. Son 163 asalariados valencianos: solo da para la tasa global y para hombres y mujeres por separado, ambos con n < 100.
- No se combinan las dos fuentes en una sola cifra, porque difieren en pregunta, modo y universo (ver [validacion.md](validacion.md)).

## Tipología (MCA + Ward)

*Pendiente.* El planteamiento es este:

- **Casos**: los afiliados (`mbtru` = 1).
- **Variables activas**: clase u ocupación, estudios, sector, contrato, edad y sexo.
- **Procedimiento**: MCA con `prince` y clúster jerárquico de Ward con `scipy` sobre las coordenadas factoriales. Se prueban de 3 a 5 clústeres.
- **Muestras**: primero las rondas 1–10 (réplica de Martín Artiles) y después con la 11 (actualización).

Antes de implementarlo hay que leer el artículo para fijar cuatro cosas: qué variables y categorías usa, cuántas dimensiones retiene, qué criterio de corte aplica y cómo trata la falta de `tporgwk` y `wrkctra` en las primeras rondas.

**Problemas conocidos para la réplica:**
- España no tiene `mbtru` en 2012.
- 2020 es autocumplimentado.
- La ocupación pasa de ISCO-88 a ISCO-08.

## Diferencias con los estudios originales

| Estudio | Diferencia | Por qué |
|---|---|---|
| Funcas (ISSP 2022–2024) | No se replica por ahora | Las condiciones de GESIS prohíben procesar los datos con IA |
| Martín Artiles (ESS 2002–2020) | *Pendiente de leer el artículo* | — |
