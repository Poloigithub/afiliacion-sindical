"""Serie CIS de afiliación sindical, paso 1: armonización.

Propósito: leer los estudios del inventario (paso 0) y crear un único fichero con las
mismas variables y categorías para todos. No calcula tasas (paso 2).

Clasificación validada por el usuario el 2026-12-03:
    A1  batería de asociaciones, presencial, solo nacionalidad española: 3005, 3195
    A2  pregunta directa, autoadministrada (internet o papel): 3462, 3506
    B   tabla aparte y marcada: 3135 (pregunta de A2, modo presencial) y 3490 (batería
        telefónica con una sola categoría de «pasado»)
    C   fuera de las tasas: 3436 (mención espontánea; no separa actual de pasado)

Variables que crea (una fila por persona entrevistada):
    estudio, anio, serie, peso, peso_ccaa
    afiliado_actual      1 actual, 0 pasado o nunca, NaN si N.C. (3436: siempre NaN)
    afiliado_alguna_vez  1 actual o pasado, 0 nunca, NaN si N.C. (3436: P1A_13 = 1 → 1;
                         sin mención o sin asociación → 0)
    sexo, edad, grupo_edad (18-24, 25-34, 35-44, 45-54, 55-64, 65+)
    estudios4            Hasta primaria / Secundaria 1ª etapa / Secundaria 2ª etapa y FP /
                         Superiores («Otros» y N.C. → NaN)
    ocupacion4           a partir del gran grupo CNO-11 o CIUO-08 (los grandes grupos 1-9
                         coinciden): Directivos y profesionales (1-2) / Técnicos y
                         administrativos (3-4) / Servicios y comercio (5) / Manuales (6-9).
                         Militares, inclasificables y N.C. → NaN
    situacion            Asalariado ocupado / Cuenta propia ocupado / Parado / Jubilado /
                         Estudiante / Otra
    contrato             Indefinido / Temporal (solo 3005, 3135, 3195)
    sector               Público (Administración o empresa pública) / Privado (empresa
                         privada, sin fines de lucro, servicio doméstico); 3436 y 3490: NaN
    horas, jornada       horas semanales; Completa (>= 30) / Parcial (< 30), el mismo corte
                         que la ESS (solo 3135, 3462, 3506)
    ccaa, cv             código CCAA del CIS y 1 si es la Comunitat Valenciana (10)
    u_asal               1 si trabaja, es asalariado y tiene 18-64 años (universo principal)

Ocupados asalariados: «trabaja» en la situación laboral y asalariado en la situación
profesional. Las personas en prácticas o becarias (3135 P79 = 4; 3462 y 3506 SITLAB = 4)
quedan fuera, igual que en los barómetros, donde no existe esa categoría.

Pesos: 3005 y 3195 no tienen (peso = 1, «Ponderación: no procede»); 3135 PESO2;
3436 y 3490 PESO (y PESOCCAA); 3462 y 3506 PESOFIN.

Entradas: data/raw/cis/<código>/datos/<código>.sav (3490: data/raw/cis/3490/3490.sav).
Salida: data/interim/cis_serie.parquet
Paso: serie CIS, 1.
"""
import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
sys.path.insert(0, str(AQUI))
from comun import INTERIM  # noqa: E402

inv = importlib.import_module("00_inventario")
ESTUDIOS, CODIGOS, ruta = inv.ESTUDIOS, inv.CODIGOS, inv.ruta

SERIE = {"3005": "A1", "3195": "A1", "3462": "A2", "3506": "A2",
         "3135": "B", "3490": "B", "3436": "C"}
ANIO = {"3005": 2013, "3135": 2016, "3195": 2017, "3436": 2024, "3462": 2024,
        "3490": 2024, "3506": 2025}

# Estudios: códigos de ESTUDIOS en cada estudio (etiquetas comprobadas en el paso 0).
ESTUDIOS4 = ["Hasta primaria", "Secundaria 1ª etapa", "Secundaria 2ª etapa y FP", "Superiores"]
MAPA_ESTUDIOS = {
    "barometro": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2, 6: 3},             # 3005, 3195, 3436, 3490
    "3135": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2, 8: 2, 6: 3},            # 8 = cualificación profesional
    "esge": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2, 6: 2, 7: 3},            # 3462, 3506
}
OCUPACION4 = ["Directivos y profesionales", "Técnicos y administrativos",
              "Servicios y comercio", "Manuales"]
MAPA_OCUP = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 3, 7: 3, 8: 3, 9: 3}
VAR_OCUP = {"3005": "OCUPA11", "3195": "OCUMAR11", "3135": "OCUMAR11", "3436": "CNO11",
            "3462": "OCUPAISCO08", "3506": "OCUPAISCO08", "3490": "OCU"}
GRUPOS_EDAD = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
SITUACION = ["Asalariado ocupado", "Cuenta propia ocupado", "Parado", "Jubilado",
             "Estudiante", "Otra"]


def cat(codigos: pd.Series, mapa: dict, etiquetas: list) -> pd.Categorical:
    idx = codigos.map(mapa)
    return pd.Categorical.from_codes(idx.fillna(-1).astype(int), etiquetas)


def situacion(c: str, d: pd.DataFrame, e: dict) -> pd.Categorical:
    v_lab, cod_trab = e["trabaja"]
    v_pro, cod_asal = e["asal"]
    lab, pro = d[v_lab], d[v_pro]
    trabaja = lab.isin(cod_trab)
    if c in ("3005", "3195", "3436", "3490"):
        parado, jubilado, estudiante, otra = lab.isin([4, 5]), lab.isin([2, 3]), lab == 6, lab.isin([7, 8])
        propia = pro.isin([2, 3, 4, 5, 6] if c in ("3436", "3490") else [3, 4, 5, 6])
    elif c == "3135":
        parado, jubilado, estudiante, otra = lab == 2, lab == 6, lab == 3, lab.isin([4, 5, 7, 8])
        propia = pro.isin([3, 4, 5])
    else:  # 3462, 3506
        parado, jubilado, estudiante, otra = lab.isin([2, 3]), lab == 7, lab == 5, lab.isin([4, 6, 8])
        propia = pro.isin([2, 3, 4, 5])
    s = np.select([trabaja & pro.isin(cod_asal), trabaja & propia, parado, jubilado, estudiante, otra],
                  list(range(6)), -1)
    return pd.Categorical.from_codes(s, SITUACION)


def armonizar(c: str) -> pd.DataFrame:
    e = ESTUDIOS[c]
    d, _ = pyreadstat.read_sav(ruta(c))
    h = pd.DataFrame(index=d.index)
    h["estudio"], h["anio"], h["serie"] = c, ANIO[c], SERIE[c]
    h["peso"] = d[e["peso"]] if e["peso"] else 1.0
    h["peso_ccaa"] = d[e["peso_ccaa"]] if e.get("peso_ccaa") else h["peso"]

    s = d[e["sind"]]
    cod = CODIGOS[c]
    if c == "3436":
        h["afiliado_actual"] = np.nan
        h["afiliado_alguna_vez"] = (s == 1).astype(float)  # vacío = sin asociación → 0
    else:
        valido = s.isin(cod["actual"] + cod["pasado"] + cod["nunca"])
        h["afiliado_actual"] = s.isin(cod["actual"]).astype(float).where(valido)
        h["afiliado_alguna_vez"] = s.isin(cod["actual"] + cod["pasado"]).astype(float).where(valido)
    h["sind_cod"] = s  # código original, para reproducir lo publicado (N.C. incluido)

    h["sexo"] = pd.Categorical.from_codes(d[e["sexo"]].map({1: 0, 2: 1}).fillna(-1).astype(int),
                                          ["Hombre", "Mujer"])
    h["edad"] = d[e["edad"]].where(d[e["edad"]].between(18, 110))
    h["grupo_edad"] = pd.cut(h["edad"], [17, 24, 34, 44, 54, 64, 200], labels=GRUPOS_EDAD)

    clave = "3135" if c == "3135" else ("esge" if c in ("3462", "3506") else "barometro")
    h["estudios4"] = cat(d["ESTUDIOS"], MAPA_ESTUDIOS[clave], ESTUDIOS4)
    h["ocupacion4"] = cat(d[VAR_OCUP[c]], MAPA_OCUP, OCUPACION4)
    h["situacion"] = situacion(c, d, e)

    if e["contrato"]:
        v = e["contrato"].split()[0]
        h["contrato"] = cat(d[v], {1: 0, 2: 1}, ["Indefinido", "Temporal"])
    else:
        h["contrato"] = pd.Categorical([None] * len(d), ["Indefinido", "Temporal"])
    if e["sector"]:
        mapa = {1: 0, 2: 0, 3: 1, 4: 1, 5: 1} if c != "3135" else {1: 0, 2: 0, 3: 1, 4: 1}
        h["sector"] = cat(d[e["sector"]], mapa, ["Público", "Privado"])
    else:
        h["sector"] = pd.Categorical([None] * len(d), ["Público", "Privado"])
    if e["horas"]:
        tope = 96 if c == "3135" else 168  # 3135: 97 = «100 o más», 98-99 perdidos
        horas = d[e["horas"]].where(d[e["horas"]].between(1, tope))
        if c == "3135":
            horas = horas.where(d[e["horas"]] != 97, 100)
        h["horas"] = horas
    else:
        h["horas"] = np.nan
    h["jornada"] = pd.Categorical.from_codes(
        np.select([h["horas"] >= 30, h["horas"] < 30], [0, 1], -1), ["Completa", "Parcial"])

    h["ccaa"] = d["CCAA"]
    h["cv"] = (d["CCAA"] == 10).astype(int)
    h["u_asal"] = ((h["situacion"] == "Asalariado ocupado") & h["edad"].between(18, 64)).astype(int)
    return h


def main():
    partes = []
    for c in ESTUDIOS:
        if not ruta(c).exists():
            raise SystemExit(f"Falta {ruta(c)}; no se sustituye por otro fichero")
        partes.append(armonizar(c))
    df = pd.concat(partes, ignore_index=True)
    for col in ["estudio", "serie"]:
        df[col] = df[col].astype("category")
    INTERIM.mkdir(parents=True, exist_ok=True)
    df.to_parquet(INTERIM / "cis_serie.parquet", index=False)

    # Resumen de control: casos válidos por variable en el universo principal.
    u = df[df["u_asal"] == 1]
    resumen = u.groupby("estudio", observed=True).agg(
        serie=("serie", "first"), n_u_asal=("u_asal", "size"),
        afil_actual=("afiliado_actual", "count"), sexo=("sexo", "count"),
        estudios=("estudios4", "count"), ocupacion=("ocupacion4", "count"),
        contrato=("contrato", "count"), sector=("sector", "count"), jornada=("jornada", "count"),
        cv=("cv", "sum"))
    print(resumen.to_string())
    print("\nSituación (todas las edades):")
    print(pd.crosstab(df["estudio"], df["situacion"]).to_string())


if __name__ == "__main__":
    main()
