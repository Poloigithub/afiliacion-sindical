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
