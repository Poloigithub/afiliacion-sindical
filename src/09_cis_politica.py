"""CIS 3490: participación sindical, motivos, comportamiento político y clase subjetiva.

Propósito: aprovechar lo que solo tiene el CIS 3490 (diciembre de 2024):
    1. Participación: % de afiliados que «participan activamente» frente a los que solo pertenecen.
    2. Motivos: principal motivo para pertenecer a un sindicato (afiliados actuales), para haber
       pertenecido y para dejarlo (antiguos afiliados).
    3. Voto: recuerdo de voto en las generales de 2023, agrupado, según la situación de afiliación.
    4. Participación electoral en 2023, ideología media (1 izquierda - 10 derecha) y dificultad
       para llegar a fin de mes, según la situación de afiliación.
    5. Clase subjetiva: tasa de afiliación por la clase social con la que se identifica cada persona.
Universos: asalariados de 18 a 64 años para tasas y voto (comparables con el resto del
proyecto); población de 18 años o más para motivos (hay pocos afiliados asalariados). Peso
PESO (España) y PESOCCAA (Comunitat Valenciana). IC de Wilson con n efectivo de Kish; aviso
n < 100. La Comunitat Valenciana solo tiene 163 asalariados: sus cifras son orientativas.

Entradas: data/interim/cis3490.parquet (paso 3).
Salidas: output/tablas/cis_politica.csv (+ .md).
Paso del pipeline: 9 (CIS: participación y política).
"""
import sys

import pandas as pd

from comun import INTERIM, TABLAS, tasa_ponderada

SIT = {"Actual": "Afiliados", "Antes": "Antiguos afiliados", "Nunca": "Nunca afiliados"}


def distribucion(g, col, peso, bloque, ambito, universo, grupo):
    """% de cada categoría de `col` en el grupo, con IC (cada categoría como 0/1)."""
    v = g[g[col].notna()].copy()
    filas = []
    for cat_ in v[col].astype("object").dropna().unique():
        v["_y"] = (v[col].astype("object") == cat_).astype(float)
        r = tasa_ponderada(v, y="_y", peso=peso)
        filas.append({"bloque": bloque, "ambito": ambito, "universo": universo, "grupo": grupo,
                      "categoria": str(cat_), **r, "peso": peso})
    return filas


def main() -> None:
    ruta = INTERIM / "cis3490.parquet"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}: ejecuta antes src/03_load_cis.py")
    c = pd.read_parquet(ruta)
    c["situacion"] = c.afiliacion3.astype("object").map(SIT)
    asal = c[c.asalariado & c.edad_18_64]
    adultos = c[c.edad >= 18]
    filas = []
    ambitos = [("España", "peso", lambda d: d), ("Comunitat Valenciana", "peso_ccaa", lambda d: d[d.cv])]

    for ambito, peso, f in ambitos:
        # 1. Participación activa entre afiliados
        for universo, base in [("Asalariados 18-64", asal), ("Población 18+", adultos)]:
            af = f(base)[f(base).afiliado == 1]
            r = tasa_ponderada(af, y="afiliado_activo", peso=peso)
            filas.append({"bloque": "Participación activa", "ambito": ambito, "universo": universo,
                          "grupo": "Afiliados", "categoria": "Participa activamente", **r, "peso": peso})
        # 5. Clase subjetiva (tasa de afiliación)
        for cat_, g in f(asal).groupby("clase_subjetiva", observed=True):
            filas.append({"bloque": "Tasa de afiliación por clase subjetiva", "ambito": ambito,
                          "universo": "Asalariados 18-64", "grupo": "Clase subjetiva", "categoria": str(cat_),
                          **tasa_ponderada(g, peso=peso), "peso": peso})
        # 3-4. Voto, participación, ideología y fin de mes por situación de afiliación
        for sit, g in f(asal).groupby("situacion"):
            filas += distribucion(g, "voto_2023", peso, "Voto 2023 (votantes)", ambito, "Asalariados 18-64", sit)
            for col, bloque in [("voto_participo", "Votó en 2023"), ("fin_de_mes_dificil", "Le cuesta llegar a fin de mes")]:
                filas.append({"bloque": bloque, "ambito": ambito, "universo": "Asalariados 18-64", "grupo": sit,
                              "categoria": "Sí", **tasa_ponderada(g, y=col, peso=peso), "peso": peso})
            v = g[g.ideologia_1_10.notna()]
            if len(v):
                media = (v.ideologia_1_10 * v[peso]).sum() / v[peso].sum()
                filas.append({"bloque": "Ideología media (1-10)", "ambito": ambito, "universo": "Asalariados 18-64",
                              "grupo": sit, "categoria": "Media", "n": len(v), "tasa": media,
                              "aviso": "n<100" if len(v) < 100 else "", "peso": peso})

    # 2. Motivos (solo España: en la CV hay muy pocos casos)
    for col, bloque, sel in [("motivo_pertenencia", "Motivo para pertenecer (afiliados)", "afiliado"),
                             ("motivo_pertenencia_pasada", "Motivo por el que perteneció (antiguos afiliados)", None),
                             ("motivo_abandono", "Motivo para dejarlo (antiguos afiliados)", None)]:
        filas += distribucion(adultos, col, "peso", bloque, "España", "Población 18+",
                              "Afiliados" if sel else "Antiguos afiliados")

    t = pd.DataFrame(filas)
    cols = ["bloque", "ambito", "universo", "grupo", "categoria", "n", "n_afiliados", "tasa", "ic_inf", "ic_sup",
            "n_ef", "aviso", "peso"]
    t = t[[c_ for c_ in cols if c_ in t]].rename(columns={"tasa": "valor", "n_afiliados": "n_si"})
    t.round({"valor": 2, "ic_inf": 2, "ic_sup": 2, "n_ef": 1}).to_csv(TABLAS / "cis_politica.csv", index=False)
    pd.set_option("display.width", 220)
    esp = t[t.ambito == "España"]
    for b in esp.bloque.unique():
        print(f"\n## {b}")
        print(esp[esp.bloque == b][["grupo", "categoria", "n", "valor", "ic_inf", "ic_sup", "aviso"]]
              .sort_values(["grupo", "valor"], ascending=[True, False]).round(1).to_string(index=False))
    cv = t[(t.ambito == "Comunitat Valenciana") & (t.bloque == "Participación activa")]
    print("\nCV participación activa:\n", cv[["universo", "n", "valor", "aviso"]].round(1).to_string(index=False))


if __name__ == "__main__":
    main()
