"""Utilidades compartidas del pipeline.

Propósito: rutas del proyecto y comprobación de que existen los microdatos.
Entradas: ninguna (lee la estructura de carpetas).
Salidas: constantes de ruta y funciones auxiliares.
Paso del pipeline: transversal (lo importan todos los scripts).
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
RAW = RAIZ / "data" / "raw"
INTERIM = RAIZ / "data" / "interim"
TABLAS = RAIZ / "output" / "tablas"
GRAFICOS = RAIZ / "output" / "graficos"

EXTENSIONES = {".sav", ".csv", ".dta", ".zip", ".por"}


def ficheros_fuente(fuente: str) -> list[Path]:
    """Devuelve los ficheros de microdatos de data/raw/<fuente>/ (ess, issp o cis)."""
    carpeta = RAW / fuente
    return sorted(p for p in carpeta.rglob("*") if p.suffix.lower() in EXTENSIONES)


def exigir_ficheros(fuente: str) -> list[Path]:
    """Como ficheros_fuente, pero aborta con un mensaje claro si no hay ninguno."""
    ficheros = ficheros_fuente(fuente)
    if not ficheros:
        raise SystemExit(
            f"No hay microdatos en {RAW / fuente}. Consulta el README (sección 'Datos')."
        )
    return ficheros


# ---------------------------------------------------------------------------
# Tasas ponderadas (pasos 4 y 6)
# ---------------------------------------------------------------------------
Z95 = 1.959963984540054
UMBRAL_N = 100


def tasa_ponderada(g, y: str = "afiliado", peso: str = "pspwght") -> dict:
    """Tasa ponderada de `y` (0/1) con IC 95 % de Wilson sobre el n efectivo de Kish.

    Excluye las filas con `y` o `peso` perdidos. Devuelve n sin ponderar, afiliados
    sin ponderar, tasa e IC en %, n efectivo y aviso si n < 100.
    """
    import numpy as np

    g = g[g[y].notna() & g[peso].notna()]
    n = len(g)
    if n == 0:
        return {"n": 0, "n_afiliados": 0, "tasa": np.nan, "ic_inf": np.nan, "ic_sup": np.nan,
                "n_ef": np.nan, "aviso": "sin datos"}
    w = g[peso].to_numpy(float)
    v = g[y].to_numpy(float)
    p = float(np.average(v, weights=w))
    neff = float(w.sum() ** 2 / (w ** 2).sum())
    z2 = Z95 ** 2
    den = 1 + z2 / neff
    centro = (p + z2 / (2 * neff)) / den
    medio = Z95 * np.sqrt(p * (1 - p) / neff + z2 / (4 * neff ** 2)) / den
    return {"n": n, "n_afiliados": int(v.sum()), "tasa": 100 * p,
            "ic_inf": 100 * max(0.0, centro - medio), "ic_sup": 100 * min(1.0, centro + medio),
            "n_ef": neff, "aviso": "n<100" if n < UMBRAL_N else ""}


def tabla_tasas(df, por: list, y: str = "afiliado", peso: str = "pspwght"):
    """Aplica `tasa_ponderada` a cada combinación de `por` (columnas categóricas)."""
    import pandas as pd

    filas = []
    for clave, g in df.groupby(por, observed=True, dropna=True):
        clave = clave if isinstance(clave, tuple) else (clave,)
        filas.append({**dict(zip(por, clave)), **tasa_ponderada(g, y, peso)})
    return pd.DataFrame(filas)


# ---------------------------------------------------------------------------
# Clase social a partir de la ocupación (esquema de Oesch, versión simplificada)
# ---------------------------------------------------------------------------
# Horizontal (lógica de trabajo, Oesch 2006) para asalariados, a partir de ISCO a 2-3 dígitos.
# Vertical (cualificación) en 4 niveles: gran grupo ISCO 1-2 / 3 / 4-8 / 9.
# Se aplica igual a ISCO-88 (rondas 1-5) e ISCO-08 (rondas 6-11) con las diferencias de
# códigos de cada versión; las fuerzas armadas (gran grupo 0) quedan sin clase.
OESCH_LOGICA = ["Técnica", "Organizativa", "Sociocultural", "Administrativa", "Servicios", "Producción"]
OESCH_NIVEL = ["Servicio alto (directivos y profesionales)", "Servicio bajo (técnicos)",
               "Trabajadores cualificados", "Trabajadores no cualificados"]


def _logica(isco: float, version: str):
    import math
    if isco is None or (isinstance(isco, float) and math.isnan(isco)):
        return None
    c = int(isco)
    g1, g2, g3 = c // 1000, c // 100, c // 10
    if g1 == 0:
        return None
    if g1 == 1:
        return "Organizativa"
    if version == "ISCO-08":
        tecnica = {21, 25, 31, 35}
        org = {24, 33}
        socio = {22, 23, 26, 32, 34}
    else:  # ISCO-88: los subgrupos 24 y 34 mezclan lógicas
        tecnica = {21, 31}
        org = set()
        socio = {22, 23, 32, 33}
        if g2 == 24:
            return "Organizativa" if g3 == 241 else "Sociocultural"
        if g2 == 34:
            return "Organizativa" if g3 in (341, 342, 343, 344) else "Sociocultural"
    if g2 in tecnica:
        return "Técnica"
    if g2 in org:
        return "Organizativa"
    if g2 in socio:
        return "Sociocultural"
    if g1 == 4:
        return "Administrativa"
    if g1 == 5 or g2 in (91, 94, 95, 96):
        return "Servicios"
    if g1 in (6, 7, 8) or g2 in (92, 93):
        return "Producción"
    return None


def clase_oesch(isco, isco_version):
    """Devuelve (lógica de trabajo, nivel vertical) para un código ISCO de asalariado."""
    import pandas as pd

    logica = [(_logica(i, v) if pd.notna(i) else None) for i, v in zip(isco, isco_version)]
    g1 = pd.Series(isco).floordiv(1000)
    nivel = g1.map({1: OESCH_NIVEL[0], 2: OESCH_NIVEL[0], 3: OESCH_NIVEL[1], 4: OESCH_NIVEL[2],
                    5: OESCH_NIVEL[2], 6: OESCH_NIVEL[2], 7: OESCH_NIVEL[2], 8: OESCH_NIVEL[2],
                    9: OESCH_NIVEL[3]})
    return (pd.Categorical(logica, categories=OESCH_LOGICA),
            pd.Categorical(nivel, categories=OESCH_NIVEL, ordered=True))
