# Informe: perfil de la afiliación sindical en España

[← README](../README.md) · [Metodología](../docs/metodologia.md) · [Validación](../docs/validacion.md)

> Resumen en diapositivas: [resumen_presentacion.pdf](resumen_presentacion.pdf).

> **En construcción (2026-12-01).** Este informe se irá completando a medida que avance el pipeline. Por ahora solo hay estimaciones provisionales de exploración. No hay tablas en `output/tablas/` ni gráficos en `output/graficos/`.

## 1. Metodología breve

*Pendiente.* Resumen de [docs/metodologia.md](../docs/metodologia.md) cuando se cierre el universo.

## 2. Tasas de afiliación (ESS)

*Pendiente* (paso 4, `src/04_tasas.py`).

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
