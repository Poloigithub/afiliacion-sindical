# Informe: perfil de la afiliación sindical en España

[← README](../README.md) · [Metodología](../docs/metodologia.md) · [Validación](../docs/validacion.md)

> Resumen en diapositivas: [resumen_presentacion.pdf](resumen_presentacion.pdf).

> **En construcción (2026-12-01).** Este informe se irá completando a medida que avance el pipeline. Hechos: carga de la ESS (paso 1) y tasas (paso 4). Pendientes: tipología (paso 5), CIS (paso 3) y Comunitat Valenciana en el pipeline (paso 6). La presentación-resumen es anterior a las tasas del paso 4.

## 1. Metodología breve

*Pendiente.* Resumen de [docs/metodologia.md](../docs/metodologia.md) cuando se cierre el universo.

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

*Pendiente* (paso 5, `src/05_tipologia.py`).

## 5. Comunitat Valenciana

Estimaciones **provisionales**: asalariados de 16 (ESS) o 18 (CIS) a 64 años.

| Fuente | Periodo | n | Tasa | IC 95 % | Peso |
|---|---|---|---|---|---|
| ESS (rondas 3–11 sin la 6) | 2006–2023 | 617 | 18,3 % | 15,4–21,7 | `pspwght` |
| CIS 3490 | Diciembre de 2024 | 163 | 25,8 % | 19,4–33,3 | `PESOCCAA` |

Las dos fuentes difieren en la pregunta, el modo y el universo. Ver [docs/validacion.md](../docs/validacion.md#cifras-provisionales-propias-sin-comparación-publicada).

## 6. Diferencias con los estudios originales

*Pendiente.*

## 7. Limitaciones

- **Tamaño de muestra:** menos de 100 asalariados valencianos por ronda en la ESS y 163 en el CIS 3490.
- **Cambios entre rondas:** España no tiene afiliación en 2012 (ESS6), 2020 se hizo en modo autocumplimentado y la ocupación pasa de ISCO-88 a ISCO-08. Detalle en [docs/variables.md](../docs/variables.md#rupturas-de-serie-ess).
- **Afiliación declarada frente a registrada:** las encuestas recogen lo que dice la persona entrevistada. La ESS incluye además «organizaciones similares».
