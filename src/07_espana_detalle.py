"""Análisis de detalle de la afiliación sindical en España (ESS): género, edad y determinantes.

Propósito: completar las tasas del paso 4 con siete análisis:
    1. Desafiliación: % de afiliados actuales, antiguos y nunca afiliados por ronda.
    2. Género y edad: tasas por sexo × grupo de edad, brecha de género por ronda y por
       sector, contrato y jornada, y peso de las mujeres entre los afiliados.
    3. Generaciones: tasas por cohorte de nacimiento y ronda (efecto edad frente a cohorte).
    4. Envejecimiento de la afiliación: edad media, % 50+, % mujeres y % sector público
       entre los afiliados de cada ronda.
    5. Tamaño del establecimiento.
    6. Actitudes: ideología, igualitarismo, satisfacción con la democracia, religiosidad y
       percepción de ingresos según la situación de afiliación.
    7. Modelo logístico: efecto de cada variable con las demás constantes (odds ratios) y
       brechas de género y edad brutas frente a ajustadas (probabilidades predichas).
    8. Clase y renta: tasas por clase de Oesch (lógica de trabajo y nivel de cualificación,
       construidas desde ISCO; ver comun.clase_oesch), por decil de ingresos del hogar
       (desde 2008) y por percepción subjetiva de los ingresos.
    10. Perfil: composición de los afiliados (sexo, edad, estudios, sector, contrato, jornada,
        clase, tamaño del centro) por periodo y por ronda, comparada con la de todos los asalariados.
    9. Voto: participación en las últimas generales por situación de afiliación (todas las
       rondas) y bloque votado en 2019 y 2023 (rondas 10 y 11), para la población de 16 años o más.
Universo: asalariados ocupados de 16 a 64 años (U1; ver docs/metodologia.md), salvo la
desafiliación, que se da también para toda la población de 16 años o más. Peso pspwght.
La ronda 6 (2012) no tiene afiliación para España.

Entradas: data/interim/ess_es.parquet (paso 1).
Salidas (output/tablas/, cada una con su .md):
    es_desafiliacion.csv, es_genero_edad.csv, es_cohortes.csv, es_envejecimiento.csv,
    es_tamano.csv, es_actitudes.csv, es_modelo.csv, es_brechas_ajustadas.csv,
    es_clase_renta.csv, es_voto.csv, es_perfil.csv
Paso del pipeline: 7 (análisis de detalle para España).
"""
import sys
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

from comun import INTERIM, TABLAS, clase_oesch, tabla_tasas, tasa_ponderada

warnings.filterwarnings("ignore")
PESO = "pspwght"


def preparar() -> tuple[pd.DataFrame, pd.DataFrame]:
    ruta = INTERIM / "ess_es.parquet"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}: ejecuta antes src/01_load_ess.py")
    d = pd.read_parquet(ruta)
    d["edad3"] = pd.cut(d.edad, [15, 34, 49, 64], labels=["16-34", "35-49", "50-64"])
    d["periodo"] = pd.cut(d.ronda, [0, 5, 9, 11], labels=["2002-2010", "2014-2018", "2020-2023"])
    nac = d.anio - d.edad
    d["cohorte"] = pd.cut(nac, [1900, 1949, 1964, 1979, 1994, 2010],
                          labels=["Antes de 1950", "1950-1964", "1965-1979", "1980-1994", "1995 o después"])
    d["clase_logica"], d["clase_nivel"] = clase_oesch(d["isco"], d["isco_version"])
    u = d[d.asalariado_ocupado & d.edad_16_64 & d.afiliado.notna()].copy()
    return d, u


def media_ponderada(g, col):
    g = g[g[col].notna()]
    return np.average(g[col], weights=g[PESO]) if len(g) else np.nan


def desafiliacion(d):
    filas = []
    for nombre, filtro in [("Asalariados ocupados 16-64", d.asalariado_ocupado & d.edad_16_64),
                           ("Población 16+", d.edad >= 16)]:
        s = d[filtro & d.afiliacion3.notna()]
        for r, g in s.groupby("ronda"):
            w = g.groupby("afiliacion3", observed=False)[PESO].sum()
            for cat_, v in (100 * w / w.sum()).items():
                filas.append({"universo": nombre, "ronda": r, "anio": int(g.anio.iloc[0]),
                              "situacion": cat_, "pct": v, "n": len(g), "peso": PESO})
    return pd.DataFrame(filas)


def genero_edad(u):
    partes = []
    def add(por, analisis, periodos=True):
        """Agregado 2002-2023 y, si procede, cada periodo (columna `periodo`)."""
        t = tabla_tasas(u, por)
        t.insert(0, "analisis", analisis)
        t["periodo"] = "2002-2023"
        partes.append(t)
        if periodos:
            t = tabla_tasas(u, ["periodo"] + por)
            t.insert(0, "analisis", analisis)
            t["periodo"] = t["periodo"].astype(str)
            partes.append(t)
    add(["sexo"], "Sexo")
    add(["sexo", "grupo_edad"], "Sexo × edad")
    add(["sexo", "edad3"], "Sexo × edad (3 grupos)")
    add(["sexo", "ronda"], "Sexo × ronda", periodos=False)
    add(["edad3", "ronda"], "Edad × ronda", periodos=False)
    add(["sexo", "sector"], "Sexo × sector")
    add(["sexo", "contrato"], "Sexo × contrato")
    add(["sexo", "jornada"], "Sexo × jornada")
    add(["edad3", "contrato"], "Edad × contrato")
    add(["edad3", "sector"], "Edad × sector")
    t = pd.concat(partes, ignore_index=True)
    for c in ["sexo", "grupo_edad", "edad3", "ronda", "sector", "contrato", "jornada"]:
        if c in t:
            t[c] = t[c].astype("object")
    t["peso"] = PESO
    # Peso de las mujeres entre afiliados y entre asalariados, por ronda
    filas = []
    for r, g in u.groupby("ronda"):
        af = g[g.afiliado == 1]
        filas.append({"analisis": "Mujeres entre afiliados y asalariados", "ronda": r,
                      "pct_mujeres_afiliados": 100 * af[af.sexo == "Mujer"][PESO].sum() / af[PESO].sum(),
                      "pct_mujeres_asalariados": 100 * g[g.sexo == "Mujer"][PESO].sum() / g[PESO].sum(),
                      "n": len(af), "peso": PESO})
    return pd.concat([t, pd.DataFrame(filas)], ignore_index=True)


def cohortes(u):
    t = tabla_tasas(u, ["cohorte", "ronda"])
    t["cohorte"] = t["cohorte"].astype(str)
    t["anio"] = t.ronda.map(u.groupby("ronda").anio.first())
    t["edad_media"] = [media_ponderada(u[(u.cohorte == c) & (u.ronda == r)], "edad")
                       for c, r in zip(t.cohorte, t.ronda)]
    t["peso"] = PESO
    return t


def envejecimiento(u):
    filas = []
    for r, g in u.groupby("ronda"):
        af = g[g.afiliado == 1]
        w = af[PESO]
        filas.append({"ronda": r, "anio": int(g.anio.iloc[0]), "n_afiliados": len(af),
                      "edad_media_afiliados": media_ponderada(af, "edad"),
                      "edad_media_asalariados": media_ponderada(g, "edad"),
                      "pct_50_mas_afiliados": 100 * w[af.edad >= 50].sum() / w.sum(),
                      "pct_mujeres_afiliados": 100 * w[af.sexo == "Mujer"].sum() / w.sum(),
                      "pct_publico_afiliados": (100 * w[af.sector == "Público"].sum() / w[af.sector.notna()].sum()
                                                if af.sector.notna().any() else np.nan),
                      "pct_universitarios_afiliados": 100 * w[af.estudios4 == "Universitarios"].sum()
                      / w[af.estudios4.notna()].sum(),
                      "peso": PESO})
    return pd.DataFrame(filas)


def tamano(u):
    t = pd.concat([tabla_tasas(u, ["tamano"]).assign(ronda="Todas"),
                   tabla_tasas(u, ["tamano", "periodo"]).assign(ronda="Por periodo")], ignore_index=True)
    t["tamano"] = t["tamano"].astype(str)
    if "periodo" in t:
        t["periodo"] = t["periodo"].astype("object").fillna("2002-2023")
    t["peso"] = PESO
    return t


def actitudes(d):
    s = d[(d.edad >= 16) & d.afiliacion3.notna()]
    filas = []
    for (per, sit), g in s.groupby(["periodo", "afiliacion3"], observed=True):
        fila = {"periodo": str(per), "situacion": str(sit), "n": len(g)}
        for col, nombre in [("izq_der", "izquierda_derecha_0_10"), ("igualitarismo", "igualitarismo_1_5"),
                            ("satisf_democracia", "satisfaccion_democracia_0_10"), ("religiosidad", "religiosidad_0_10")]:
            fila[nombre] = media_ponderada(g, col)
        v = g[g.percepcion_ingresos.notna()]
        fila["pct_ingresos_dificiles"] = (100 * v[v.percepcion_ingresos.isin(["Difícil", "Muy difícil"])][PESO].sum()
                                          / v[PESO].sum())
        fila["universo"] = "Población 16+"
        fila["peso"] = PESO
        filas.append(fila)
    return pd.DataFrame(filas)


def clase_renta(u):
    partes = []
    for var, etiqueta, extra in [("clase_nivel", "Clase: nivel de cualificación", []),
                                 ("clase_logica", "Clase: lógica de trabajo", []),
                                 ("ingresos_decil", "Decil de ingresos del hogar", []),
                                 ("percepcion_ingresos", "Percepción de los ingresos", []),
                                 ("clase_nivel", "Clase: nivel × sexo", ["sexo"])]:
        t = tabla_tasas(u, [var] + extra).rename(columns={var: "categoria"})
        t.insert(0, "variable", etiqueta)
        t["periodo"] = "2008-2023" if var == "ingresos_decil" else "2002-2023"
        partes.append(t)
        t = tabla_tasas(u, ["periodo", var] + extra).rename(columns={var: "categoria"})
        t.insert(0, "variable", etiqueta)
        t["periodo"] = t["periodo"].astype(str)
        if var == "ingresos_decil":   # los deciles empiezan en 2008: el primer periodo solo cubre 2008-2010
            t["periodo"] = t["periodo"].replace({"2002-2010": "2008-2010"})
        partes.append(t)
    t = pd.concat(partes, ignore_index=True)
    t["categoria"] = t["categoria"].astype(str)
    if "sexo" in t:
        t["sexo"] = t["sexo"].astype("object")
    t["peso"] = PESO
    return t


PERFIL_VARS = {"sexo": "Sexo", "edad3": "Edad", "estudios4": "Estudios", "sector": "Sector",
               "contrato": "Contrato", "jornada": "Jornada", "clase_nivel": "Clase (cualificación)",
               "clase_logica": "Clase (tipo de trabajo)", "tamano": "Tamaño del centro"}


def perfil(u):
    """% de cada característica entre los afiliados y entre todos los asalariados (U1).

    Por periodo (2002-2010, 2014-2018, 2020-2023) y por ronda. Se calcula sobre los casos
    válidos de cada variable, con IC 95 % (cada categoría como indicador 0/1).
    """
    filas = []
    u = u.copy()
    u["grupo"] = np.where(u.afiliado == 1, "Afiliados", "No afiliados")
    for grupo, base in [("Afiliados", u[u.afiliado == 1]), ("Todos los asalariados", u)]:
        for nivel, col in [("periodo", "periodo"), ("ronda", "ronda")]:
            for clave, g in base.groupby(col, observed=True):
                for var, etiqueta in PERFIL_VARS.items():
                    v = g[g[var].notna()].copy()
                    if len(v) == 0:
                        continue
                    for cat_ in v[var].astype("object").unique():
                        v["_y"] = (v[var].astype("object") == cat_).astype(float)
                        r = tasa_ponderada(v, y="_y")
                        filas.append({"grupo": grupo, "nivel": nivel, "periodo": str(clave) if nivel == "periodo" else "",
                                      "ronda": int(clave) if nivel == "ronda" else None,
                                      "anio": int(g.anio.iloc[0]) if nivel == "ronda" else None,
                                      "variable": etiqueta, "categoria": str(cat_), "pct": r["tasa"],
                                      "ic_inf": r["ic_inf"], "ic_sup": r["ic_sup"], "n_validos": r["n"],
                                      "aviso": r["aviso"]})
        for nivel, col in [("periodo", "periodo"), ("ronda", "ronda")]:
            for clave, g in base.groupby(col, observed=True):
                filas.append({"grupo": grupo, "nivel": nivel, "periodo": str(clave) if nivel == "periodo" else "",
                              "ronda": int(clave) if nivel == "ronda" else None,
                              "anio": int(g.anio.iloc[0]) if nivel == "ronda" else None,
                              "variable": "Edad media", "categoria": "Años", "pct": media_ponderada(g, "edad"),
                              "n_validos": int(g.edad.notna().sum()), "aviso": ""})
    t = pd.DataFrame(filas)
    t["peso"] = PESO
    return t


def voto(d):
    s = d[(d.edad >= 16) & d.afiliacion3.notna()].copy()
    s["situacion"] = s.afiliacion3.astype("object").map({"Actual": "Afiliados", "Antes": "Antiguos afiliados",
                                                         "Nunca": "Nunca afiliados"})
    filas = []
    for (r, sit), g in s.groupby(["ronda", "situacion"]):
        filas.append({"analisis": "Votó en las últimas generales", "ronda": r, "anio": int(g.anio.iloc[0]),
                      "situacion": sit, "categoria": "Sí", **tasa_ponderada(g, y="voto_participo")})
        if r in (10, 11):
            v = g[g.voto_bloque.notna()].copy()
            for cat_ in v.voto_bloque.cat.categories:
                v["_y"] = (v.voto_bloque == cat_).astype(float)
                filas.append({"analisis": "Bloque votado (votantes)", "ronda": r, "anio": int(g.anio.iloc[0]),
                              "situacion": sit, "categoria": cat_, **tasa_ponderada(v, y="_y")})
    t = pd.DataFrame(filas)
    t["eleccion"] = t.ronda.map({10: "Generales nov. 2019", 11: "Generales jul. 2023"})
    t["peso"] = PESO
    return t


def modelo(u):
    """Logit ponderado (pesos normalizados a n) con errores robustos, rondas 4-11 (sector desde 2008)."""
    m = u[(u.ronda >= 4)].dropna(subset=["sexo", "grupo_edad", "estudios4", "contrato", "jornada",
                                         "sector", "tamano"]).copy()
    m = m[m.sector != "Otro"]
    for c in ["sexo", "grupo_edad", "estudios4", "contrato", "jornada", "sector", "tamano"]:
        m[c] = m[c].astype(str)
    m["ronda"] = m.ronda.astype(str)
    m["w"] = m[PESO] / m[PESO].mean()
    ref = {"sexo": "Hombre", "grupo_edad": "35-44", "estudios4": "Secundarios", "contrato": "Indefinido",
           "jornada": "Completa", "sector": "Privado", "tamano": "25-99", "ronda": "11"}
    f = "afiliado ~ " + " + ".join(f"C({v}, Treatment('{r}'))" for v, r in ref.items())
    res = smf.glm(f, data=m, family=sm.families.Binomial(), freq_weights=m["w"]).fit(cov_type="HC1")
    ci = res.conf_int()
    tabla = pd.DataFrame({"termino": res.params.index, "coef": res.params.values,
                          "odds_ratio": np.exp(res.params.values), "or_ic_inf": np.exp(ci[0].values),
                          "or_ic_sup": np.exp(ci[1].values), "p_valor": res.pvalues.values})
    tabla["variable"] = tabla.termino.str.extract(r"C\((\w+),")[0]
    tabla["categoria"] = tabla.termino.str.extract(r"\[T\.(.+)\]")[0]
    tabla["referencia"] = tabla.variable.map(ref)
    tabla["n"] = len(m)
    tabla["pseudo_r2_mcfadden"] = 1 - res.llf / res.llnull

    # Brechas brutas frente a ajustadas: probabilidad predicha media al fijar cada categoría
    filas = []
    for var in ["sexo", "grupo_edad", "sector", "contrato", "jornada"]:
        for cat_ in sorted(m[var].unique()):
            mm = m.copy()
            mm[var] = cat_
            ajustada = 100 * np.average(res.predict(mm), weights=m.w)
            sub = m[m[var] == cat_]
            bruta = 100 * np.average(sub.afiliado, weights=sub.w)
            filas.append({"variable": var, "categoria": cat_, "tasa_bruta": bruta, "tasa_ajustada": ajustada,
                          "n": len(sub)})
    brechas = pd.DataFrame(filas)
    brechas["nota"] = "Ajustada = probabilidad media predicha si todos tuvieran esa categoría, con el resto igual"
    return tabla, brechas


def main() -> None:
    d, u = preparar()
    TABLAS.mkdir(parents=True, exist_ok=True)
    salidas = {"es_desafiliacion": desafiliacion(d), "es_genero_edad": genero_edad(u),
               "es_cohortes": cohortes(u), "es_envejecimiento": envejecimiento(u), "es_tamano": tamano(u),
               "es_actitudes": actitudes(d), "es_clase_renta": clase_renta(u), "es_voto": voto(d), "es_perfil": perfil(u)}
    salidas["es_modelo"], salidas["es_brechas_ajustadas"] = modelo(u)
    for nombre, t in salidas.items():
        t.round(4).to_csv(TABLAS / f"{nombre}.csv", index=False)
    pd.set_option("display.width", 220)
    ge = salidas["es_genero_edad"]
    print(ge[ge.analisis == "Sexo × edad (3 grupos)"][["sexo", "edad3", "n", "tasa", "ic_inf", "ic_sup"]].round(1).to_string(index=False))
    print(salidas["es_brechas_ajustadas"].round(1).to_string(index=False))
    print(salidas["es_envejecimiento"].round(1).to_string(index=False))
    dz = salidas["es_desafiliacion"]
    print(dz[dz.universo.str.startswith("Asal")].pivot(index="anio", columns="situacion", values="pct").round(1).to_string())
    print(salidas["es_clase_renta"][["variable", "categoria", "sexo", "n", "tasa", "aviso"]].round(1).to_string(index=False))
    v = salidas["es_voto"]
    print(v[v.analisis.str.startswith("Bloque")].pivot_table(index=["eleccion", "categoria"], columns="situacion", values="tasa").round(1).to_string())
    print(salidas["es_modelo"][["variable", "categoria", "odds_ratio", "or_ic_inf", "or_ic_sup", "p_valor"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
