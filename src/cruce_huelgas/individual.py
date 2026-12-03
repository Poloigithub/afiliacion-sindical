"""H4 a nivel individual: afiliación sindical, sexo, asociacionismo y huelga.

Propósito: H4 encontró que las actividades con más afiliación hacen más huelga (correlación
entre 15 grupos). Este script comprueba si eso se repite en las personas y añade la
pregunta de si las mujeres son más asociativas que los hombres.

Hipótesis (formuladas antes de calcular):
    I1 Las personas afiliadas a un sindicato han hecho huelga más que las no afiliadas, en
       mujeres y en hombres.
    I2 La relación se mantiene a igual sexo, edad, estudios, ocupación y asociacionismo no
       sindical (es decir, no es solo que «quien se asocia, participa»).
    I3 Las mujeres pertenecen a más asociaciones que los hombres.
    I4 Si I3 se cumple, a igual asociacionismo general las mujeres están menos afiliadas a
       sindicatos que los hombres.

Fuentes:
    CIS 3490 «Participación política» (diciembre de 2024, telefónico, residentes de 18 y más
    años, n = 2.562), peso PESO. Serie B de este proyecto: tablas aparte, no se mezcla con la
    serie A. Variables: ASOCIACIONES_1..11 (pertenencia a 11 tipos de asociación; la 2 es el
    sindicato), ACTI_10 («Participar en una huelga»: últimos 12 meses / antes / nunca),
    SEXO, EDAD, ESTUDIOS, SITLAB, RELALAB y OCU (CNO-11 a 1 dígito).
    ESS rondas 1-9 (2002-2018), variable wrkorg («Ha trabajado en otra organización o
    asociación en los últimos 12 meses»), peso pspwght. Rondas 10-11 preguntan otra cosa
    (volunfp, voluntariado), que se da aparte.

Limitaciones: ACTI_10 incluye las huelgas generales (8M, generales de 2010 y 2012) y no dice
en qué empresa ni sector; es autodeclarado. Corte transversal: no ordena en el tiempo
afiliación y huelga.

Entradas: data/raw/cis/3490/3490.sav, data/raw/ess/sav/ESS{1..11}*.sav, data/interim/ess_es.parquet.
Salidas: output/tablas/hu_i*.csv y output/graficos/hu_individual.png.
Uso: .venv/bin/python -I src/cruce_huelgas/individual.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat
import patsy
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import INTERIM, RAW, TABLAS, tabla_tasas, tasa_ponderada  # noqa: E402

ASOC = {1: "Partido político", 2: "Sindicato", 3: "Colegio profesional", 4: "Asociación empresarial",
        5: "Caridad o ayuda social", 6: "Club deportivo", 7: "Grupo cultural o de ocio",
        8: "Ecologista", 9: "Pacifista o de derechos humanos", 10: "Juvenil o estudiantil",
        11: "Otra (AFA, vecinal...)"}
NO_SINDICALES = [k for k in ASOC if k != 2]
OCU3 = {1: "Directivos, profesionales y técnicos", 2: "Directivos, profesionales y técnicos",
        3: "Directivos, profesionales y técnicos", 4: "Administrativos y servicios",
        5: "Administrativos y servicios", 6: "Manuales", 7: "Manuales", 8: "Manuales", 9: "Manuales"}


def guardar(df: pd.DataFrame, nombre: str) -> None:
    df.to_csv(TABLAS / f"{nombre}.csv", index=False, float_format="%.4f")
    print(f"  {nombre}.csv ({len(df)} filas)")


def p_sexo(g: pd.DataFrame, y: str, peso: str) -> float:
    """p-valor de la diferencia entre mujeres y hombres (logit ponderado, errores robustos HC1)."""
    g = g.dropna(subset=[y, peso, "mujer"])
    X = sm.add_constant(g[["mujer"]].astype(float))
    w = g[peso] / g[peso].mean()
    m = sm.GLM(g[y], X, family=sm.families.Binomial(), var_weights=w).fit(cov_type="HC1")
    return float(m.pvalues["mujer"])


def cargar_3490() -> pd.DataFrame:
    cols = [f"ASOCIACIONES_{k}" for k in ASOC] + ["ACTI_10", "SEXO", "EDAD", "ESTUDIOS", "SITLAB",
                                                  "RELALAB", "OCU", "PESO"]
    d, _ = pyreadstat.read_sav(str(RAW / "cis" / "3490" / "3490.sav"), usecols=cols, user_missing=True)
    h = pd.DataFrame(index=d.index)
    h["mujer"] = d["SEXO"].map({1: 0.0, 2: 1.0})
    h["sexo"] = d["SEXO"].map({1: "Hombre", 2: "Mujer"})
    h["edad"] = d["EDAD"]
    h["grupo_edad"] = pd.cut(d["EDAD"], [17, 34, 44, 54, 64, 120],
                             labels=["18-34", "35-44", "45-54", "55-64", "65+"]).astype(str)
    h["estudios4"] = d["ESTUDIOS"].map({1: "Primarios", 2: "Primarios", 3: "Secundarios", 4: "Secundarios",
                                        5: "FP", 6: "Universitarios"})
    h["ocupacion3"] = d["OCU"].map(OCU3)
    h["asal"] = (d["SITLAB"] == 1) & (d["RELALAB"] == 1) & d["EDAD"].between(18, 64)
    # Pertenencia actual (1 participa activamente, 2 pertenece sin participar); 8 y 9 → NaN
    for k in ASOC:
        h[f"asoc_{k}"] = d[f"ASOCIACIONES_{k}"].map({1: 1.0, 2: 1.0, 3: 0.0, 4: 0.0})
    h["afiliacion3"] = d["ASOCIACIONES_2"].map({1: "Afiliado ahora", 2: "Afiliado ahora",
                                                3: "Afiliado antes", 4: "Nunca afiliado"})
    otras = h[[f"asoc_{k}" for k in NO_SINDICALES]]
    h["n_otras"] = otras.sum(axis=1, min_count=len(NO_SINDICALES))  # NaN si falta alguna respuesta
    h["alguna_otra"] = (h["n_otras"] > 0).where(h["n_otras"].notna()).astype(float)
    h["otras_cat"] = pd.cut(h["n_otras"], [-1, 0, 1, 20], labels=["Ninguna", "Una", "Dos o más"]).astype(str)
    # Huelga: 1 últimos 12 meses, 2 antes, 3 nunca pero podría, 4 nunca y no lo haría; 8, 9 → NaN
    h["huelga_alguna"] = d["ACTI_10"].map({1: 1.0, 2: 1.0, 3: 0.0, 4: 0.0})
    h["huelga_12m"] = d["ACTI_10"].map({1: 1.0, 2: 0.0, 3: 0.0, 4: 0.0})
    h["no_lo_haria"] = d["ACTI_10"].map({1: 0.0, 2: 0.0, 3: 0.0, 4: 1.0})
    h["peso"] = d["PESO"]
    return h


def i1_huelga(h: pd.DataFrame) -> pd.DataFrame:
    u = h[h.asal]
    filas = []
    for y, etiqueta in [("huelga_alguna", "Ha hecho huelga alguna vez"),
                        ("huelga_12m", "Ha hecho huelga en los últimos 12 meses"),
                        ("no_lo_haria", "Nunca la haría")]:
        for por in (["sexo", "afiliacion3"], ["afiliacion3"], ["sexo"]):
            t = tabla_tasas(u, por, y=y, peso="peso")
            t["medida"] = etiqueta
            filas.append(t)
        t = pd.DataFrame([tasa_ponderada(u, y, "peso")])
        t["medida"] = etiqueta
        filas.append(t)
    t = pd.concat(filas, ignore_index=True)
    t[["sexo", "afiliacion3"]] = t[["sexo", "afiliacion3"]].fillna("Total")
    t = t.rename(columns={"tasa": "pct", "n_afiliados": "n_si"})
    return t[["medida", "sexo", "afiliacion3", "n", "n_si", "pct", "ic_inf", "ic_sup", "aviso"]]


def i2_modelos(h: pd.DataFrame) -> pd.DataFrame:
    u = h[h.asal]
    base = ["C(afiliacion3, Treatment('Nunca afiliado'))", "mujer"]
    especs = {
        "M1 afiliación y sexo": base,
        "M2 + edad, estudios y ocupación": base + ["C(grupo_edad)", "C(estudios4)", "C(ocupacion3)"],
        "M3 + otras asociaciones": base + ["C(grupo_edad)", "C(estudios4)", "C(ocupacion3)",
                                           "C(otras_cat, Treatment('Ninguna'))"],
        "M4 = M3 + afiliación × sexo": base + ["C(afiliacion3, Treatment('Nunca afiliado')):mujer",
                                               "C(grupo_edad)", "C(estudios4)", "C(ocupacion3)",
                                               "C(otras_cat, Treatment('Ninguna'))"],
    }
    filas = []
    for y in ["huelga_alguna", "huelga_12m"]:
        for nombre, fx in especs.items():
            d = u.dropna(subset=[y, "peso", "afiliacion3", "mujer", "grupo_edad", "estudios4",
                                 "ocupacion3", "n_otras"])
            d = d[(d.estudios4.notna()) & (d.ocupacion3.notna())]
            X = patsy.dmatrix(" + ".join(fx), d, return_type="dataframe")
            w = d["peso"] / d["peso"].mean()
            m = sm.GLM(d[y], X, family=sm.families.Binomial(), var_weights=w).fit(cov_type="HC1")
            ci = m.conf_int()
            # Efecto medio de estar afiliado ahora frente a nunca, por sexo
            ef = {}
            for etiqueta, s in [("total", d), ("mujeres", d[d.mujer == 1]), ("hombres", d[d.mujer == 0])]:
                p = {}
                for nivel in ["Afiliado ahora", "Nunca afiliado"]:
                    c = s.copy()
                    c["afiliacion3"] = pd.Categorical([nivel] * len(c), categories=sorted(d.afiliacion3.unique()))
                    Xc = patsy.build_design_matrices([X.design_info], c, return_type="dataframe")[0]
                    p[nivel] = np.average(m.predict(Xc), weights=s["peso"])
                ef[etiqueta] = 100 * (p["Afiliado ahora"] - p["Nunca afiliado"])
            for term in m.params.index:
                if term == "Intercept":
                    continue
                filas.append({"y": y, "modelo": nombre, "n": int(m.nobs), "termino": term,
                              "odds_ratio": np.exp(m.params[term]), "or_inf": np.exp(ci.loc[term, 0]),
                              "or_sup": np.exp(ci.loc[term, 1]), "p": m.pvalues[term],
                              "efecto_afiliado_pp_total": ef["total"], "efecto_afiliado_pp_mujeres": ef["mujeres"],
                              "efecto_afiliado_pp_hombres": ef["hombres"]})
    t = pd.DataFrame(filas)
    t["termino"] = (t["termino"].str.replace("C(afiliacion3, Treatment('Nunca afiliado'))", "afiliación", regex=False)
                    .str.replace("C(otras_cat, Treatment('Ninguna'))", "otras asociaciones", regex=False)
                    .str.replace("C(", "", regex=False).str.replace(")", "", regex=False))
    return t


def i3_asociacionismo(h: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for universo, u in [("Residentes 18+", h), ("Asalariados 18-64", h[h.asal])]:
        cols = [(f"asoc_{k}", v) for k, v in ASOC.items()] + [("alguna_otra", "Alguna asociación no sindical")]
        for c, nombre in cols:
            r = {"universo": universo, "asociacion": nombre}
            for s in ["Mujer", "Hombre"]:
                t = tasa_ponderada(u[u.sexo == s], c, "peso")
                k = "mujeres" if s == "Mujer" else "hombres"
                r |= {f"n_{k}": t["n"], f"pct_{k}": t["tasa"], f"ic_inf_{k}": t["ic_inf"], f"ic_sup_{k}": t["ic_sup"]}
            r["diferencia_m_h"] = r["pct_mujeres"] - r["pct_hombres"]
            r["p"] = p_sexo(u, c, "peso")
            filas.append(r)
        # número medio de asociaciones no sindicales
        r = {"universo": universo, "asociacion": "Nº medio de asociaciones no sindicales"}
        for s, k in [("Mujer", "mujeres"), ("Hombre", "hombres")]:
            g = u[(u.sexo == s) & u.n_otras.notna()]
            r[f"n_{k}"] = len(g)
            r[f"pct_{k}"] = np.average(g.n_otras, weights=g.peso)
        r["diferencia_m_h"] = r["pct_mujeres"] - r["pct_hombres"]
        filas.append(r)
    return pd.DataFrame(filas)


def i4_sindicato_segun_otras(h: pd.DataFrame) -> pd.DataFrame:
    u = h[h.asal & h.n_otras.notna()]
    t = tabla_tasas(u, ["otras_cat", "sexo"], y="asoc_2", peso="peso")
    t2 = tabla_tasas(u, ["sexo"], y="asoc_2", peso="peso")
    t2["otras_cat"] = "Total"
    t = pd.concat([t, t2], ignore_index=True).rename(columns={"tasa": "afiliacion_sindical",
                                                              "n_afiliados": "n_afiliados_sind"})
    orden = {"Ninguna": 0, "Una": 1, "Dos o más": 2, "Total": 3}
    return t.sort_values(["otras_cat", "sexo"], key=lambda s: s.map(orden) if s.name == "otras_cat" else s)


def i5_ess() -> pd.DataFrame:
    ess = pd.read_parquet(INTERIM / "ess_es.parquet")
    filas = []
    for f in sorted((RAW / "ess" / "sav").glob("ESS*.sav")):
        _, meta = pyreadstat.read_sav(str(f), metadataonly=True)
        var = "wrkorg" if "wrkorg" in meta.column_names else "volunfp"
        d, _ = pyreadstat.read_sav(str(f), usecols=["cntry", "idno", "essround", var])
        d = d[d.cntry == "ES"]
        if d.empty:
            continue
        d["y"] = d[var].map({1: 1.0, 2: 0.0})
        m = ess.merge(d[["essround", "idno", "y"]].rename(columns={"essround": "ronda"}), on=["ronda", "idno"])
        if m.empty:
            continue
        for universo, u in [("Residentes 16+", m[m.edad >= 16]),
                            ("Asalariados ocupados 16-64", m[m.asalariado_ocupado & m.edad_16_64])]:
            u = u.assign(mujer=(u.sexo == "Mujer").astype(float).where(u.sexo.notna()))
            p = p_sexo(u, "y", "pspwght")
            for s in ["Mujer", "Hombre"]:
                g = u[u.sexo == s]
                t = tasa_ponderada(g, "y")
                a = tasa_ponderada(g, "afiliado")
                filas.append({"ronda": int(m.ronda.iloc[0]), "anio": int(m.anio.iloc[0]), "variable": var,
                              "universo": universo, "sexo": s, "n": t["n"], "pct_asociacion": t["tasa"],
                              "ic_inf": t["ic_inf"], "ic_sup": t["ic_sup"], "p_dif_sexo": p,
                              "afiliacion_sindical": a["tasa"]})
    return pd.DataFrame(filas).sort_values(["universo", "ronda", "sexo"])


def main() -> None:
    h = cargar_3490()
    u = h[h.asal]
    print(f"CIS 3490: {len(h)} entrevistas · asalariados 18-64: {len(u)} · "
          f"huelga válida: {int(u.huelga_alguna.notna().sum())} · otras asociaciones completas: "
          f"{int(u.n_otras.notna().sum())}")
    guardar(i1_huelga(h), "hu_i1_huelga_afiliacion")
    guardar(i2_modelos(h), "hu_i2_modelos")
    guardar(i3_asociacionismo(h), "hu_i3_asociacionismo")
    guardar(i4_sindicato_segun_otras(h), "hu_i4_sindicato_segun_otras")
    guardar(i5_ess(), "hu_i5_ess_asociacion")


if __name__ == "__main__":
    main()
