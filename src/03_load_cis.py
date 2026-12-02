"""Carga y armonización del CIS 3490 «Participación política» (diciembre de 2024).

Propósito: leer los microdatos del estudio 3490, recodificar la pertenencia a un sindicato
(ASOCIACIONES_2) y las variables de situación laboral, edad, sexo, estudios, ocupación y
comunidad autónoma, y conservar los pesos PESO (España) y PESOCCAA (por comunidad).
No filtra el universo: deja banderas (`asalariado`, `edad_18_64`) para el paso 6.

Entradas: data/raw/cis/3490/3490.sav (descomprimido de MD3490.zip; ver README).
Salidas: data/interim/cis3490.parquet (un registro por persona entrevistada).
Paso del pipeline: 3 (carga CIS).

Recodificaciones: docs/variables.md, sección «CIS 3490».
"""
import sys

import numpy as np
import pandas as pd
import pyreadstat

from comun import INTERIM, RAW

ORIGINALES = ["CCAA", "SITLAB", "RELALAB", "SEXO", "EDAD", "OCU", "ESTUDIOS", "PESO", "PESOCCAA",
              "ASOCIACIONES_2"]
CCAA = {1: "Andalucía", 2: "Aragón", 3: "Asturias", 4: "Illes Balears", 5: "Canarias", 6: "Cantabria",
        7: "Castilla-La Mancha", 8: "Castilla y León", 9: "Cataluña", 10: "Comunitat Valenciana",
        11: "Extremadura", 12: "Galicia", 13: "Madrid", 14: "Murcia", 15: "Navarra", 16: "País Vasco",
        17: "La Rioja", 18: "Ceuta", 19: "Melilla"}


def cat(serie, mapa, orden):
    return pd.Categorical(serie.map(mapa), categories=orden, ordered=True)


def main() -> None:
    ruta = RAW / "cis" / "3490" / "3490.sav"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}. Descomprime MD3490.zip en data/raw/cis/3490/ (README).")
    # user_missing=True conserva 8 (N.S.), 9 (N.C.) y 0 (N.P.) para recodificarlos aquí.
    d, _ = pyreadstat.read_sav(str(ruta), usecols=ORIGINALES, user_missing=True)

    h = pd.DataFrame(index=d.index)
    h["estudio"] = 3490
    h["anio"] = 2024
    # Afiliación: 1 pertenece y participa, 2 pertenece sin participar, 3 perteneció, 4 nunca; 8, 9 → NaN
    h["afiliacion3"] = cat(d["ASOCIACIONES_2"], {1: "Actual", 2: "Actual", 3: "Antes", 4: "Nunca"},
                           ["Actual", "Antes", "Nunca"])
    h["afiliado"] = d["ASOCIACIONES_2"].map({1: 1.0, 2: 1.0, 3: 0.0, 4: 0.0})
    h["afiliado_activo"] = d["ASOCIACIONES_2"].map({1: 1.0, 2: 0.0, 3: 0.0, 4: 0.0})
    h["edad"] = d["EDAD"]
    h["edad_18_64"] = d["EDAD"].between(18, 64)
    h["grupo_edad"] = pd.cut(d["EDAD"], [17, 34, 44, 54, 64], labels=["18-34", "35-44", "45-54", "55-64"])
    h["edad2"] = pd.cut(d["EDAD"], [17, 44, 64], labels=["18-44", "45-64"])
    h["sexo"] = cat(d["SEXO"], {1: "Hombre", 2: "Mujer"}, ["Hombre", "Mujer"])
    h["estudios4"] = cat(d["ESTUDIOS"], {1: "Primarios", 2: "Primarios", 3: "Secundarios", 4: "Secundarios",
                                         5: "FP", 6: "Universitarios"},
                         ["Primarios", "Secundarios", "FP", "Universitarios"])
    h["trabaja"] = d["SITLAB"] == 1
    h["asalariado"] = h["trabaja"] & (d["RELALAB"] == 1)
    h["ocupacion_cno1"] = d["OCU"].where(d["OCU"].between(1, 10)).astype("Int8")
    h["ccaa"] = cat(d["CCAA"], CCAA, list(CCAA.values()))
    h["cv"] = d["CCAA"] == 10
    h["peso"] = d["PESO"]
    h["peso_ccaa"] = d["PESOCCAA"]

    INTERIM.mkdir(parents=True, exist_ok=True)
    h.to_parquet(INTERIM / "cis3490.parquet", index=False)
    u = h[h.asalariado & h.edad_18_64]
    print(f"Registros: {len(h)} · asalariados 18-64: {len(u)} · en la C. Valenciana: {int(u.cv.sum())}")
    print(f"Afiliación válida (asalariados 18-64): {int(u.afiliado.notna().sum())} · "
          f"perdidos: {int(u.afiliado.isna().sum())}")
    print(f"Guardado: {INTERIM / 'cis3490.parquet'} ({h.shape[1]} columnas)")
    # Comprobación: PESOCCAA tiene media 1 dentro de cada comunidad (redondeo del fichero: ~1e-6).
    np.testing.assert_allclose(h.groupby("ccaa", observed=True).peso_ccaa.mean(), 1, atol=1e-4)


if __name__ == "__main__":
    main()
