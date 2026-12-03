"""Serie CIS de afiliación sindical, paso 2b: perfil del afiliado.

Propósito: composición de los afiliados actuales frente a la de todos los asalariados
ocupados de 18 a 64 años, por sexo, edad, estudios, ocupación, contrato, sector y jornada.
La diferencia (afiliados − asalariados, en puntos) dice qué rasgos están sobrerrepresentados
entre los afiliados.

Por estudio y, en las series A, agrupando los dos estudios de cada una (A1: 2013+2017;
A2: 2024+2025). Los estudios B van en una tabla aparte. 3436 (C) no tiene afiliación
actual y no entra.

Porcentajes ponderados sobre los casos válidos de cada variable. Pesos: 3005 y 3195
ninguno; 3135 PESO2; 3490 PESO; 3462 y 3506 PESOFIN. Aviso `n<100` cuando hay menos de
100 afiliados válidos en la variable.

Entrada: data/interim/cis_serie.parquet (paso 1).
Salidas: output/tablas/cis_serie_perfil.csv y cis_serie_perfil_b.csv (+ .md).
Paso: serie CIS, 2.
"""
import importlib
import sys
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
sys.path.insert(0, str(AQUI))
from comun import INTERIM, TABLAS, UMBRAL_N  # noqa: E402

t = importlib.import_module("02_tasas")
GRUPOS, GRUPO_A, PESO_TXT = t.GRUPOS, t.GRUPO_A, t.PESO_TXT


def composicion(g: pd.DataFrame, var: str) -> pd.DataFrame:
    g = g[g[var].notna() & g["afiliado_actual"].notna()]
    todos = g.groupby(var, observed=True)["peso"].sum()
    afil = g[g["afiliado_actual"] == 1].groupby(var, observed=True)["peso"].sum()
    out = pd.DataFrame({"pct_asalariados": 100 * todos / todos.sum(),
                        "pct_afiliados": 100 * afil.reindex(todos.index, fill_value=0) / afil.sum()})
    out["diferencia"] = out["pct_afiliados"] - out["pct_asalariados"]
    out["n_asalariados"] = len(g)
    out["n_afiliados"] = int((g["afiliado_actual"] == 1).sum())
    return out.round(1).reset_index().rename(columns={var: "categoria"})


def perfil(df: pd.DataFrame, agrupar_series: bool) -> pd.DataFrame:
    u = df[(df["u_asal"] == 1) & df["afiliado_actual"].notna()]
    bloques = [(e, g) for e, g in u.groupby("estudio", observed=True)]
    if agrupar_series:
        bloques += [(GRUPO_A[s], g) for s, g in u.groupby("serie", observed=True) if s in GRUPO_A]
    partes = []
    for etiqueta, g in bloques:
        pesos = ", ".join(sorted({PESO_TXT[e] for e in g["estudio"].astype(str).unique()}))
        for var, nombre in GRUPOS.items():
            if g[var].notna().sum() == 0:
                continue
            c = composicion(g, var)
            c.insert(0, "variable", nombre)
            c.insert(0, "estudio", etiqueta)
            c.insert(0, "serie", g["serie"].iloc[0])
            c["peso_usado"] = pesos
            c["aviso"] = (c["n_afiliados"] < UMBRAL_N).map({True: "n<100", False: ""})
            partes.append(c)
    return pd.concat(partes, ignore_index=True)


def main():
    df = pd.read_parquet(INTERIM / "cis_serie.parquet")
    df["estudio"] = df["estudio"].astype(str)
    pa = perfil(df[df["serie"].isin(["A1", "A2"])], agrupar_series=True)
    pb = perfil(df[df["serie"] == "B"], agrupar_series=False)
    pa.to_csv(TABLAS / "cis_serie_perfil.csv", index=False)
    pb.to_csv(TABLAS / "cis_serie_perfil_b.csv", index=False)
    agr = pa[pa["estudio"].str.contains("agrupada")]
    print(agr.pivot_table(index=["variable", "categoria"], columns="estudio",
                          values=["pct_afiliados", "pct_asalariados"], observed=True).round(1).to_string())


if __name__ == "__main__":
    main()
