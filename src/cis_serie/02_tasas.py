"""Serie CIS de afiliación sindical, pasos 2 y 3: tasas y validación.

Propósito:
    1. Validación (paso 3): con el fichero armonizado, reproduce los marginales publicados
       por el CIS (base: toda la muestra, N.C. incluido). Si alguna cifra se desvía más de
       0,5 puntos, el script se detiene sin escribir tasas.
    2. Tasas (paso 2) de afiliación actual y «alguna vez» por estudio, con IC 95 % de
       Wilson sobre el n efectivo de Kish (`comun.tasa_ponderada`), en dos universos:
           asalariados ocupados de 18 a 64 años (principal)
           toda la población de 18 años y más (referencia, comparable con lo publicado)
       N.C. queda fuera del denominador, a diferencia de la validación.
    3. Tasas por grupo en el universo principal: sexo, edad, estudios, ocupación,
       contrato, sector y jornada. Por estudio y, para las series A, agrupando los dos
       estudios de cada serie (A1: 2013+2017; A2: 2024+2025), que comparten pregunta y modo.
    4. Comunitat Valenciana: solo en los estudios con 100 o más asalariados de 18 a 64 en
       la comunidad (3462, 3490 y, para «alguna vez», 3436). Peso PESOCCAA donde existe
       (3436, 3490); en 3462, PESOFIN.

Series (validadas el 2026-12-03): A1 = 3005, 3195; A2 = 3462, 3506; B = 3135, 3490;
C = 3436 (solo «alguna vez», como dato descriptivo). Las series A y B van en tablas distintas.

Pesos: 3005 y 3195 ninguno (columna `peso` = «ninguno»); 3135 PESO2; 3436 y 3490 PESO;
3462 y 3506 PESOFIN.

Entrada: data/interim/cis_serie.parquet (paso 1).
Salidas (output/tablas/, cada una con su .md):
    cis_serie_validacion.csv
    cis_serie_tasas.csv        series A1 y A2
    cis_serie_tasas_b.csv      estudios B y el dato descriptivo de C
    cis_serie_grupos.csv       series A1 y A2, por grupo
    cis_serie_grupos_b.csv     estudios B, por grupo
Pasos: serie CIS, 2 y 3.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import INTERIM, TABLAS, UMBRAL_N, tasa_ponderada  # noqa: E402

PESO_TXT = {"3005": "ninguno", "3195": "ninguno", "3135": "PESO2", "3436": "PESO",
            "3490": "PESO", "3462": "PESOFIN", "3506": "PESOFIN"}
PESO_CCAA_TXT = {"3436": "PESOCCAA", "3490": "PESOCCAA", "3462": "PESOFIN"}
FECHA = {"3005": "nov. 2013", "3135": "abr.-jun. 2016", "3195": "nov. 2017",
         "3436": "ene. 2024", "3462": "may.-jul. 2024", "3490": "dic. 2024",
         "3506": "mar.-may. 2025"}
GRUPO_A = {"A1": "A1 agrupada (3005+3195)", "A2": "A2 agrupada (3462+3506)"}

# Publicado por el CIS (marginales sobre toda la muestra). Fuente: documento de resultados
# de cada estudio (es<código>mar.pdf) y planteamiento del usuario.
PUBLICADO = [
    ("3005", "pertenece y participa", [1], 3.4), ("3005", "pertenece sin participar", [2], 4.0),
    ("3005", "nunca", [5], 83.2),
    ("3195", "pertenece y participa", [1], 2.9), ("3195", "pertenece sin participar", [2], 4.8),
    ("3195", "nunca", [5], 83.0),
    ("3135", "actual", [1], 7.8), ("3135", "pasado", [2], 13.3), ("3135", "nunca", [3], 78.7),
    ("3436", "menciona sindicatos", [1], 6.5),
    ("3462", "actual", [1], 12.1), ("3462", "pasado", [2], 15.3), ("3462", "nunca", [3], 70.5),
    ("3506", "actual", [1], 11.7), ("3506", "pasado", [2], 19.2), ("3506", "nunca", [3], 67.7),
]
N_PUBLICADO = {"3005": 2472, "3195": 2482}
UMBRAL_VALIDACION = 0.5

GRUPOS = {"sexo": "Sexo", "grupo_edad": "Edad", "estudios4": "Estudios",
          "ocupacion4": "Ocupación", "contrato": "Contrato", "sector": "Sector",
          "jornada": "Jornada"}
MEDIDAS = {"afiliado_actual": "Actual", "afiliado_alguna_vez": "Alguna vez"}


def validar(df: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for est, cat, cods, pub in PUBLICADO:
        g = df[df["estudio"] == est]
        obt = 100 * g.loc[g["sind_cod"].isin(cods), "peso"].sum() / g["peso"].sum()
        filas.append({"estudio": est, "categoria": cat, "codigos": str(cods), "peso": PESO_TXT[est],
                      "publicado": pub, "obtenido": round(obt, 1), "diferencia": round(obt - pub, 2),
                      "n": len(g), "n_publicado": N_PUBLICADO.get(est, "")})
    v = pd.DataFrame(filas)
    v["estado"] = (v["diferencia"].abs() <= UMBRAL_VALIDACION).map({True: "OK", False: "PARAR"})
    for est, n in N_PUBLICADO.items():
        if (v.loc[v["estudio"] == est, "n"] != n).any():
            v.loc[v["estudio"] == est, "estado"] = "PARAR"
    return v


def fila(g, y, peso, **meta):
    r = tasa_ponderada(g, y, peso)
    return {**meta, **{k: (round(x, 2) if isinstance(x, float) else x) for k, x in r.items()}}


def tasas(df: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for est, g in df.groupby("estudio", observed=True):
        serie = g["serie"].iloc[0]
        for y, medida in MEDIDAS.items():
            if g[y].notna().sum() == 0:
                continue
            for universo, sub in [("Asalariados 18-64", g[g["u_asal"] == 1]), ("Población 18+", g)]:
                filas.append(fila(sub, y, "peso", serie=serie, estudio=est, anio=g["anio"].iloc[0],
                                  campo=FECHA[est], ambito="España", universo=universo,
                                  medida=medida, peso_usado=PESO_TXT[est]))
            cv = g[(g["u_asal"] == 1) & (g["cv"] == 1)]
            if len(cv) >= UMBRAL_N:
                filas.append(fila(cv, y, "peso_ccaa", serie=serie, estudio=est,
                                  anio=g["anio"].iloc[0], campo=FECHA[est],
                                  ambito="Comunitat Valenciana", universo="Asalariados 18-64",
                                  medida=medida, peso_usado=PESO_CCAA_TXT.get(est, PESO_TXT[est])))
    return pd.DataFrame(filas)


def grupos(df: pd.DataFrame, agrupar_series: bool) -> pd.DataFrame:
    u = df[df["u_asal"] == 1]
    bloques = [(est, g) for est, g in u.groupby("estudio", observed=True)]
    if agrupar_series:
        bloques += [(GRUPO_A[s], g) for s, g in u.groupby("serie", observed=True) if s in GRUPO_A]
    filas = []
    for etiqueta, g in bloques:
        serie = g["serie"].iloc[0]
        pesos = sorted({PESO_TXT[e] for e in g["estudio"].astype(str).unique()})
        for var, nombre in GRUPOS.items():
            if g[var].notna().sum() == 0:
                continue
            for y, medida in MEDIDAS.items():
                if g[y].notna().sum() == 0:
                    continue
                for cat, gg in g.groupby(var, observed=True):
                    filas.append(fila(gg, y, "peso", serie=serie, estudio=etiqueta,
                                      variable=nombre, categoria=cat, medida=medida,
                                      peso_usado=", ".join(pesos)))
    return pd.DataFrame(filas)


def main():
    df = pd.read_parquet(INTERIM / "cis_serie.parquet")
    df["estudio"] = df["estudio"].astype(str)
    TABLAS.mkdir(parents=True, exist_ok=True)

    v = validar(df)
    v.to_csv(TABLAS / "cis_serie_validacion.csv", index=False)
    print(v.to_string(index=False))
    if (v["estado"] == "PARAR").any():
        raise SystemExit("\nDesviación > 0,5 puntos o n distinto del publicado: se para aquí.")

    t = tasas(df)
    a = t["serie"].isin(["A1", "A2"])
    t[a].to_csv(TABLAS / "cis_serie_tasas.csv", index=False)
    t[~a].to_csv(TABLAS / "cis_serie_tasas_b.csv", index=False)

    ga = grupos(df[df["serie"].isin(["A1", "A2"])], agrupar_series=True)
    gb = grupos(df[df["serie"] == "B"], agrupar_series=False)
    ga.to_csv(TABLAS / "cis_serie_grupos.csv", index=False)
    gb.to_csv(TABLAS / "cis_serie_grupos_b.csv", index=False)

    cols = ["serie", "estudio", "ambito", "universo", "medida", "n", "tasa", "ic_inf", "ic_sup",
            "aviso", "peso_usado"]
    print("\nTasas:")
    print(t[cols].to_string(index=False))


if __name__ == "__main__":
    main()
