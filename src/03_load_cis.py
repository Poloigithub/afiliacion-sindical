"""Carga y armonización del CIS 3490 «Participación política» (diciembre de 2024).

Propósito: leer los microdatos del estudio 3490, recodificar la pertenencia a un sindicato
(ASOCIACIONES_2) y las variables de situación laboral, edad, sexo, estudios, ocupación y
comunidad autónoma, y conservar los pesos PESO (España) y PESOCCAA (por comunidad).
No filtra el universo: deja banderas (`asalariado`, `edad_18_64`) para el paso 6.

Entradas: data/raw/cis/3490/3490.sav (descomprimido de MD3490.zip; ver README).
Salidas: data/interim/cis3490.parquet (un registro por persona entrevistada).
Incluye también motivos de pertenencia y abandono del sindicato, recuerdo de voto 2023,
participación, ideología, clase social subjetiva y dificultad para llegar a fin de mes.
Paso del pipeline: 3 (carga CIS).

Recodificaciones: docs/variables.md, sección «CIS 3490».
"""
import sys

import numpy as np
import pandas as pd
import pyreadstat

from comun import INTERIM, RAW

ORIGINALES = ["CCAA", "SITLAB", "RELALAB", "SEXO", "EDAD", "OCU", "ESTUDIOS", "PESO", "PESOCCAA",
              "ASOCIACIONES_2", "ASOCIAPARTI_2", "ASOCIAPASADO_2", "ASOCIANOPAR_2", "RECUVOTOG",
              "PARTICIPACIONG", "ESCIDEOL", "CLASESOCIAL", "FINMES"]
# Recuerdo de voto 2023 agrupado (los códigos son los del fichero; resto de partidos → «Otros»).
VOTO = {1: "PSOE", 2: "PP", 3: "Vox", 21: "Sumar", 901: "Nacionalistas y regionalistas",
        902: "Nacionalistas y regionalistas", 1201: "Nacionalistas y regionalistas",
        1601: "Nacionalistas y regionalistas", 1602: "Nacionalistas y regionalistas",
        503: "Nacionalistas y regionalistas", 1501: "Nacionalistas y regionalistas",
        6: "Otros, blanco y nulo", 8995: "Otros, blanco y nulo", 8996: "Otros, blanco y nulo",
        9977: "Otros, blanco y nulo"}
ORDEN_VOTO = ["PSOE", "Sumar", "Nacionalistas y regionalistas", "PP", "Vox", "Otros, blanco y nulo"]
CLASE_SUBJ = {1: "Alta o media-alta", 2: "Alta o media-alta", 3: "Media-media", 4: "Media-baja",
              5: "Trabajadora", 8: "Trabajadora", 12: "Baja o pobre", 6: "Baja o pobre", 7: "Baja o pobre"}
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
    d, meta = pyreadstat.read_sav(str(ruta), usecols=ORIGINALES, user_missing=True)
    etiq = meta.variable_value_labels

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
    # Motivos de pertenencia, de pertenencia pasada y de abandono (etiquetas literales del CIS)
    for v, nombre in [("ASOCIAPARTI_2", "motivo_pertenencia"), ("ASOCIAPASADO_2", "motivo_pertenencia_pasada"),
                      ("ASOCIANOPAR_2", "motivo_abandono")]:
        h[nombre] = d[v].where(~d[v].isin([0, 98, 99])).map(etiq[v]).str.replace("(NO LEER) ", "", regex=False)
    # Comportamiento político
    h["voto_2023"] = pd.Categorical(d["RECUVOTOG"].map(VOTO), categories=ORDEN_VOTO)
    h["voto_2023_partido"] = d["RECUVOTOG"].where(~d["RECUVOTOG"].isin([0, 9998, 9999])).map(etiq["RECUVOTOG"])
    h["voto_participo"] = d["PARTICIPACIONG"].map({1: 1.0, 2: 0.0})
    h["ideologia_1_10"] = d["ESCIDEOL"].where(d["ESCIDEOL"].between(1, 10))
    h["clase_subjetiva"] = pd.Categorical(d["CLASESOCIAL"].map(CLASE_SUBJ),
                                          categories=["Alta o media-alta", "Media-media", "Media-baja",
                                                      "Trabajadora", "Baja o pobre"], ordered=True)
    h["fin_de_mes_dificil"] = d["FINMES"].map({1: 0.0, 2: 0.0, 3: 0.0, 4: 1.0, 5: 1.0})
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
