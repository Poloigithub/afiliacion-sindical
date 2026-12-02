"""Carga y armonización de la ESS (rondas 1–11) para España.

Propósito: leer los ficheros integrados de la ESS, quedarse con España (cntry == "ES"),
armonizar entre rondas las variables que usan las tasas (paso 4), la tipología (paso 5)
y la Comunitat Valenciana (paso 6), y marcar las rupturas de serie conocidas.
No aplica ningún filtro de universo: eso se hace en cada paso, con banderas
(`ocupado`, `asalariado`, `asalariado_ocupado`, `edad_16_64`) que deja preparadas.

Entradas: data/raw/ess/sav/ESS*.sav (ver README, sección «Datos»). Para la ronda 10 se usa
el fichero autocumplimentado ESS10SCe03_2: en el cara a cara (ESS10e03_3) España no está.
Salidas:
    data/interim/ess_es.parquet   un registro por persona entrevistada en España
    data/interim/ess_es_resumen.csv   n por ronda y n válidos de las variables clave
Paso del pipeline: 1 (carga ESS).

Recodificaciones: docs/variables.md. Decisiones: docs/decisiones.md.
"""
import sys

import numpy as np
import pandas as pd
import pyreadstat

from comun import INTERIM, RAW

FICHEROS = {
    1: "ESS1e06_7", 2: "ESS2e03_6", 3: "ESS3e03_7", 4: "ESS4e04_6", 5: "ESS5e03_6",
    6: "ESS6e02_7", 7: "ESS7e02_3", 8: "ESS8e02_3", 9: "ESS9e03_3",
    10: "ESS10SCe03_2", 11: "ESS11e04_2",
}
ANIO = {1: 2002, 2: 2004, 3: 2006, 4: 2008, 5: 2010, 6: 2012, 7: 2014, 8: 2016,
        9: 2018, 10: 2020, 11: 2023}

# Variables originales que se leen si existen en la ronda.
ORIGINALES = [
    "cntry", "essround", "idno", "mbtru", "agea", "gndr", "eisced", "pdwrk", "emplrel",
    "mnactic", "wrkctra", "tporgwk", "wkhtot", "estsz", "iscoco", "isco08", "region",
    "regioaes", "hinctnt", "hinctnta", "hincfel", "lrscale", "gincdif", "stfdem", "rlgdgr",
    "pspwght", "pweight", "dweight", "anweight", "vote",
]
# Partido votado en las últimas generales: la variable cambia de nombre y de lista en cada
# ronda. Se armoniza solo en las dos últimas (elecciones de noviembre de 2019 y de julio de 2023).
VOTO_VAR = {10: "prtvtfes", 11: "prtvtges"}
VOTO_BLOQUE = {
    10: {1: "PSOE", 2: "PP", 3: "Vox", 4: "Sumar / Unidas Podemos", 5: "Sumar / Unidas Podemos",
         6: "Otros, blanco y nulo", 7: "Sumar / Unidas Podemos", 8: "Nacionalistas y regionalistas",
         9: "Nacionalistas y regionalistas", 10: "Nacionalistas y regionalistas",
         11: "Nacionalistas y regionalistas", 12: "Nacionalistas y regionalistas",
         13: "Nacionalistas y regionalistas", 14: "PP", 15: "Sumar / Unidas Podemos",
         16: "Nacionalistas y regionalistas", 17: "Nacionalistas y regionalistas",
         18: "Nacionalistas y regionalistas", 53: "Otros, blanco y nulo", 54: "Otros, blanco y nulo",
         55: "Otros, blanco y nulo"},
    11: {1: "PP", 2: "PSOE", 3: "Vox", 4: "Sumar / Unidas Podemos", 5: "Nacionalistas y regionalistas",
         6: "Nacionalistas y regionalistas", 7: "Nacionalistas y regionalistas",
         8: "Nacionalistas y regionalistas", 9: "Nacionalistas y regionalistas",
         10: "Nacionalistas y regionalistas", 11: "Nacionalistas y regionalistas",
         12: "Otros, blanco y nulo", 50: "Otros, blanco y nulo", 51: "Otros, blanco y nulo",
         52: "Otros, blanco y nulo"},
}
ORDEN_VOTO = ["PSOE", "Sumar / Unidas Podemos", "Nacionalistas y regionalistas", "PP", "Vox",
              "Otros, blanco y nulo"]


def cat(serie: pd.Series, mapa: dict, orden: list) -> pd.Series:
    """Recodifica con `mapa` y devuelve una categórica ordenada; lo no mapeado queda NaN."""
    return pd.Categorical(serie.map(mapa), categories=orden, ordered=True)


def leer_ronda(ronda: int) -> pd.DataFrame:
    ruta = RAW / "ess" / "sav" / f"{FICHEROS[ronda]}.sav"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}. Descomprime los .zip de data/raw/ess/ en data/raw/ess/sav/ (README).")
    _, meta = pyreadstat.read_sav(str(ruta), metadataonly=True)
    cols = [c for c in ORIGINALES if c in meta.column_names]
    if ronda in VOTO_VAR:
        cols.append(VOTO_VAR[ronda])
    # Los perdidos de usuario (6/7/8/9, 66/77/88/99) se leen como NaN.
    d, _ = pyreadstat.read_sav(str(ruta), usecols=cols, apply_value_formats=False)
    d = d[d["cntry"] == "ES"].copy()
    for c in ORIGINALES:
        if c not in d:
            d[c] = np.nan
    d["voto_partido"] = d[VOTO_VAR[ronda]].map(VOTO_BLOQUE[ronda]) if ronda in VOTO_VAR else np.nan
    d["ronda"] = ronda
    d["fichero"] = FICHEROS[ronda]
    return d


def armonizar(d: pd.DataFrame) -> pd.DataFrame:
    h = pd.DataFrame(index=d.index)
    h["ronda"] = d["ronda"].astype("int8")
    h["anio"] = d["ronda"].map(ANIO).astype("int16")
    h["fichero"] = d["fichero"]
    h["idno"] = d["idno"]
    h["modo"] = np.where(d["ronda"] == 10, "autocumplimentado", "cara a cara")

    # Afiliación: mbtru 1 actual, 2 antes, 3 nunca. ESS6: vacía para España.
    h["afiliacion3"] = cat(d["mbtru"], {1: "Actual", 2: "Antes", 3: "Nunca"}, ["Actual", "Antes", "Nunca"])
    h["afiliado"] = d["mbtru"].map({1: 1.0, 2: 0.0, 3: 0.0})

    # Sociodemográficas
    h["edad"] = d["agea"]
    h["grupo_edad"] = pd.cut(d["agea"], [15, 24, 34, 44, 54, 64],
                             labels=["16-24", "25-34", "35-44", "45-54", "55-64"])
    h["edad_funcas"] = pd.cut(d["agea"], [24, 44, 64], labels=["25-44", "45-64"])
    h["edad_16_64"] = d["agea"].between(16, 64)
    h["sexo"] = cat(d["gndr"], {1: "Hombre", 2: "Mujer"}, ["Hombre", "Mujer"])

    # Estudios: eisced 1-7 (0 «no armonizable» y 55 «Other» → NaN).
    h["eisced"] = d["eisced"].where(d["eisced"].between(1, 7))
    h["estudios4"] = cat(d["eisced"], {1: "Primarios", 2: "Secundarios", 3: "FP", 4: "Secundarios",
                                       5: "FP", 6: "Universitarios", 7: "Universitarios"},
                         ["Primarios", "Secundarios", "FP", "Universitarios"])

    # Situación laboral. emplrel se refiere al empleo actual O AL ÚLTIMO.
    h["ocupado"] = d["pdwrk"] == 1
    h["asalariado"] = d["emplrel"] == 1
    h["asalariado_ocupado"] = h["ocupado"] & h["asalariado"]
    h["actividad"] = d["mnactic"]
    h["relacion_laboral"] = cat(d["emplrel"], {1: "Asalariado", 2: "Autónomo", 3: "Negocio familiar"},
                                ["Asalariado", "Autónomo", "Negocio familiar"])
    h["contrato"] = cat(d["wrkctra"], {1: "Indefinido", 2: "Temporal", 3: "Sin contrato"},
                        ["Indefinido", "Temporal", "Sin contrato"])
    h["sector"] = cat(d["tporgwk"], {1: "Público", 2: "Público", 3: "Público", 4: "Privado",
                                     5: "Privado", 6: "Otro"}, ["Público", "Privado", "Otro"])
    h["organizacion_ma"] = cat(d["tporgwk"], {1: "AAPP", 2: "Sanidad y educación", 3: "Empresa pública",
                                              4: "Empresa privada", 5: "Autónomo", 6: "Otro"},
                               ["AAPP", "Sanidad y educación", "Empresa pública", "Empresa privada",
                                "Autónomo", "Otro"])
    h["horas"] = d["wkhtot"]
    jornada = pd.Series(np.select([d["wkhtot"] < 30, d["wkhtot"] >= 30], ["Parcial", "Completa"], ""),
                        index=d.index)
    h["jornada"] = cat(jornada, {"Parcial": "Parcial", "Completa": "Completa"}, ["Completa", "Parcial"])
    h["tamano"] = cat(d["estsz"], {1: "<10", 2: "10-24", 3: "25-99", 4: "100-499", 5: "500+"},
                      ["<10", "10-24", "25-99", "100-499", "500+"])

    # Ocupación: ISCO-88 (R1-5) o ISCO-08 (R6-11); gran grupo = primer dígito (0 = militares).
    h["isco_version"] = np.where(d["isco08"].notna(), "ISCO-08", np.where(d["iscoco"].notna(), "ISCO-88", None))
    h["isco"] = d["isco08"].fillna(d["iscoco"])
    h["isco1"] = (h["isco"] // 1000).astype("Int8")

    # Ingresos: deciles solo desde R4 (hinctnta); R1-3 tienen 12 tramos no comparables.
    h["ingresos_decil"] = d["hinctnta"].where(d["hinctnta"].between(1, 10)).astype("Int8")
    h["ingresos_tramo12"] = d["hinctnt"].where(d["hinctnt"].between(1, 12)).astype("Int8")
    h["percepcion_ingresos"] = cat(d["hincfel"], {1: "Confortable", 2: "Suficiente", 3: "Difícil",
                                                  4: "Muy difícil"},
                                   ["Confortable", "Suficiente", "Difícil", "Muy difícil"])

    # Región: R1-2 sin dato; R3-4 regioaes (52 = C. Valenciana); R5-11 region NUTS2 (ES52).
    reg = d["region"].astype("string")
    h["nuts2"] = reg.where(reg.notna(), d["regioaes"].map(lambda x: f"ES{int(x)}" if pd.notna(x) else pd.NA))
    h["cv"] = (h["nuts2"] == "ES52").astype("boolean").where(h["nuts2"].notna())

    # Ilustrativas (Martín Artiles)
    h["izq_der"] = d["lrscale"]
    h["igualitarismo"] = 6 - d["gincdif"]     # gincdif 1 muy de acuerdo … 5 muy en desacuerdo → 5 = muy de acuerdo
    h["satisf_democracia"] = d["stfdem"]
    h["religiosidad"] = d["rlgdgr"]

    # Comportamiento electoral: votó en las últimas generales (entre quienes podían votar) y bloque
    h["voto_participo"] = d["vote"].map({1: 1.0, 2: 0.0})
    h["voto_bloque"] = pd.Categorical(d["voto_partido"], categories=ORDEN_VOTO)

    # Pesos. anweight no existe en R2-R3: se reconstruye como pspwght × pweight.
    h["pspwght"] = d["pspwght"]
    h["pweight"] = d["pweight"]
    h["dweight"] = d["dweight"]
    h["anweight"] = d["anweight"].fillna(d["pspwght"] * d["pweight"])
    h["anweight_reconstruido"] = d["anweight"].isna()
    return h


def resumen(h: pd.DataFrame) -> pd.DataFrame:
    g = h.groupby("ronda")
    return pd.DataFrame({
        "anio": g["anio"].first(),
        "fichero": g["fichero"].first(),
        "modo": g["modo"].first(),
        "n": g.size(),
        "n_afiliacion": g["afiliado"].count(),
        "n_asalariado_ocupado_16_64": g.apply(lambda x: (x.asalariado_ocupado & x.edad_16_64).sum(),
                                              include_groups=False),
        "n_contrato": g["contrato"].count(),
        "n_sector": g["sector"].count(),
        "n_jornada": g["jornada"].count(),
        "n_isco": g["isco"].count(),
        "isco_version": g["isco_version"].first(),
        "n_tamano": g["tamano"].count(),
        "n_ingresos_decil": g["ingresos_decil"].count(),
        "n_region": g["nuts2"].count(),
        "n_cv": g["cv"].sum(),
    }).reset_index()


def main() -> None:
    bruto = pd.concat([leer_ronda(r) for r in FICHEROS], ignore_index=True)
    h = armonizar(bruto)
    INTERIM.mkdir(parents=True, exist_ok=True)
    h.to_parquet(INTERIM / "ess_es.parquet", index=False)
    r = resumen(h)
    r.to_csv(INTERIM / "ess_es_resumen.csv", index=False)
    pd.set_option("display.width", 250)
    print(r.to_string(index=False))
    print(f"\nGuardado: {INTERIM / 'ess_es.parquet'} ({len(h)} registros, {h.shape[1]} columnas)")


if __name__ == "__main__":
    main()
