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
