"""Estimación provisional de la afiliación sindical en la Comunitat Valenciana con la ESS agregada.

Propósito: tasa ponderada (pspwght) de afiliación actual (mbtru = 1) entre asalariados
ocupados de 16-64 años (pdwrk = 1, emplrel = 1) en la CV, agregando las rondas 3-11
(sin la 6, que no tiene mbtru para España). IC de Wilson con n efectivo de Kish.
Marca las celdas con n < 100.
Entradas: carpeta con los .sav de la ESS (data/raw/ess/sav/) — primer argumento.
Salidas: tablas por pantalla.
Paso del pipeline: 6 (exploración; se convertirá en src/06_cv.py cuando se cierre el universo).

Uso:
    .venv/bin/python -I src/exploracion/cv_ess_provisional.py data/raw/ess/sav
"""
import sys

import numpy as np
import pandas as pd
import pyreadstat

P = sys.argv[1]
FICH = {3: "ESS3e03_7", 4: "ESS4e04_6", 5: "ESS5e03_6", 6: "ESS6e02_7", 7: "ESS7e02_3",
        8: "ESS8e02_3", 9: "ESS9e03_3", 10: "ESS10SCe03_2", 11: "ESS11e04_2"}
COLS = ["cntry", "mbtru", "agea", "gndr", "pdwrk", "emplrel", "wrkctra", "tporgwk", "wkhtot", "pspwght"]

trozos = []
for r, f in FICH.items():
    _, m = pyreadstat.read_sav(f"{P}/{f}.sav", metadataonly=True)
    reg = "region" if "region" in m.column_names else "regioaes"
    cols = [c for c in COLS if c in m.column_names] + [reg]
    d, _ = pyreadstat.read_sav(f"{P}/{f}.sav", usecols=cols)
    d = d[d.cntry == "ES"].copy()
    d["cv"] = d[reg].astype(str).isin(["ES52", "52.0"])
    d["ronda"] = r
    trozos.append(d.drop(columns=[reg]))
df = pd.concat(trozos, ignore_index=True)

u = df[(df.pdwrk == 1) & (df.emplrel == 1) & df.agea.between(16, 64)].copy()
u["afil"] = (u.mbtru == 1).astype(float)
u.loc[u.mbtru.isna(), "afil"] = np.nan


def tasa(g):
    g = g.dropna(subset=["afil"])
    w = g.pspwght
    if len(g) == 0:
        return pd.Series({"n": 0, "tasa": np.nan, "ic_inf": np.nan, "ic_sup": np.nan, "n_ef": np.nan})
    p = np.average(g.afil, weights=w)
    neff = w.sum() ** 2 / (w ** 2).sum()
    z = 1.96
    # Wilson con n efectivo de Kish
    den = 1 + z**2 / neff
    c = (p + z**2 / (2 * neff)) / den
    h = z * np.sqrt(p * (1 - p) / neff + z**2 / (4 * neff**2)) / den
    return pd.Series({"n": len(g), "tasa": 100 * p, "ic_inf": 100 * (c - h), "ic_sup": 100 * (c + h), "n_ef": neff})


u["periodo"] = pd.cut(u.ronda, [2, 5, 9, 11], labels=["2006-2010 (R3-5)", "2014-2018 (R7-9)", "2020-2023 (R10-11)"])
u["edad"] = pd.cut(u.agea, [15, 24, 34, 44, 54, 64], labels=["16-24", "25-34", "35-44", "45-54", "55-64"])
u["edad2"] = pd.cut(u.agea, [15, 44, 64], labels=["16-44", "45-64"])
u["sexo"] = u.gndr.map({1: "Hombre", 2: "Mujer"})
u["contrato"] = u.wrkctra.map({1: "Indefinido", 2: "Temporal", 3: "Sin contrato"})
u["sector"] = u.tporgwk.map({1: "Público", 2: "Público", 3: "Público", 4: "Privado", 5: "Privado", 6: "Otro"})
u["jornada"] = np.where(u.wkhtot < 30, "Parcial (<30 h)", np.where(u.wkhtot.notna(), "Completa", None))

pd.set_option("display.width", 200)
cv = u[u.cv & (u.ronda != 6)]
print("Asalariados 16-64 con mbtru válido, por ronda (CV):")
print(cv.dropna(subset=["afil"]).groupby("ronda").size().to_string())
print("\nESPAÑA vs CV, todas las rondas con dato (excl. R6):")
print(pd.concat({"España": tasa(u[u.ronda != 6]), "CV": tasa(cv)}, axis=1).round(1).T.to_string())
for var in ["periodo", "sexo", "edad", "edad2", "contrato", "sector", "jornada"]:
    t = cv.groupby(var, observed=True).apply(tasa, include_groups=False).round(1)
    t["aviso"] = np.where(t.n < 100, "n<100", "")
    print(f"\nCV por {var}:\n{t.to_string()}")
print("\nNota sector: tporgwk 1-3 (Admón. central/local, otro sector público, empresa pública) = Público; 4-5 = Privado; 6 = Otro. Solo desde R4.")
