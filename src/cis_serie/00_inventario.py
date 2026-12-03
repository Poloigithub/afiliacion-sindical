"""Serie CIS de afiliación sindical, paso 0: inventario de los estudios.

Propósito: documentar, para cada estudio del CIS que pregunta por afiliación sindical,
la pregunta (variable y categorías), el universo, el modo, la n, el peso, las variables
sociolaborales disponibles y el tamaño de los universos de análisis. Además reproduce las
cifras publicadas por el CIS para comprobar que se lee bien cada fichero.

No armoniza ni calcula tasas de análisis: eso es el paso 1 (01_armonizar.py).

Estudios: 3005 (nov. 2013), 3135 (abr.-jun. 2016), 3195 (nov. 2017), 3436 (ene. 2024),
3462 (may.-jul. 2024), 3506 (mar.-may. 2025) y 3490 (dic. 2024, ya usado en el paso 3
del pipeline principal; se incluye aquí solo como candidato).

Los nombres de variable y los códigos salen de los metadatos de cada .sav, leídos con
pyreadstat; el modo, las fechas y el peso oficial salen de las fichas técnicas (FT*.pdf).

Pesos usados para reproducir lo publicado:
    3005, 3195  ninguno (ficha técnica: «Ponderación: no procede»)
    3135        PESO2 (probabilidad de selección corregida por tasa de respuesta)
    3436, 3490  PESO
    3462, 3506  PESOFIN (post-estratificación por sexo, edad y estudios)

Entradas: data/raw/cis/<código>/datos/<código>.sav (3490: data/raw/cis/3490/3490.sav).
Salidas:
    output/tablas/cis_serie_inventario.csv
    output/tablas/cis_serie_reproduccion.csv
Paso: serie CIS, 0.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RAW, TABLAS  # noqa: E402

CV = 10  # código de la Comunitat Valenciana en CCAA (igual en todos los estudios)

# Variables comprobadas a mano en los metadatos de cada .sav (ver docs/variables.md).
# trabaja: (variable, códigos de «trabaja»); asal: (variable, códigos de asalariado).
ESTUDIOS = {
    "3005": dict(fecha="2013-11", modo="Presencial en domicilio", universo="Españoles 18+",
                 sind="P1102", peso=None, edad="P30", sexo="P29", trabaja=("P41", [1]),
                 asal=("P43", [1, 2]), estudios="ESTUDIOS", ocupacion="OCUPA11 (CNO11)",
                 contrato="P43 (fijo/eventual)", sector="P43A", horas=None,
                 ingresos="P47, P48", clase=None),
    "3195": dict(fecha="2017-11", modo="Presencial en domicilio", universo="Españoles 18+",
                 sind="P1102", peso=None, edad="P29", sexo="P28", trabaja=("P36", [1]),
                 asal=("P38", [1, 2]), estudios="ESTUDIOS", ocupacion="OCUMAR11 (CNO11)",
                 contrato="P38 (fijo/eventual)", sector="P38A", horas=None,
                 ingresos="P42, P43", clase=None),
    "3135": dict(fecha="2016-04/06", modo="Presencial en domicilio (ISSP)", universo="Residentes 18+",
                 sind="P88", peso="PESO2", edad="EDAD", sexo="P66", trabaja=("P79", [1]),
                 asal=("P76", [1, 2]), estudios="ESTUDIOS", ocupacion="OCUMAR11 (CNO11)",
                 contrato="P76 (fijo/eventual)", sector="P76B", horas="P74",
                 ingresos="P98, P99", clase="P94 (escala 1-10)"),
    "3436": dict(fecha="2024-01", modo="Telefónica (CATI)", universo="Residentes 18+",
                 sind="P1A_13", peso="PESO", peso_ccaa="PESOCCAA", edad="EDAD", sexo="SEXO",
                 trabaja=("SITLAB", [1]), asal=("RELALAB", [1]), estudios="ESTUDIOS",
                 ocupacion="CNO11", contrato=None, sector=None, horas=None,
                 ingresos="INGRESHOG", clase="CLASESOCIAL (subjetiva)"),
    "3462": dict(fecha="2024-05/07", modo="Autoadministrada (internet 78 %, papel 22 %; ISSP)",
                 universo="Residentes 18+", sind="UNION_1", peso="PESOFIN", edad="EDAD",
                 sexo="SEXO", trabaja=("SITLAB", [1]), asal=("EMPREL", [1]), estudios="ESTUDIOS",
                 ocupacion="OCUPAISCO08", contrato=None, sector="TYPORG1", horas="WRKHRS",
                 ingresos="NAT_INC, NAT_RINC", clase="TOPBOT (escala 1-10)"),
    "3506": dict(fecha="2025-03/05", modo="Autoadministrada (internet 78 %, papel 22 %; ISSP)",
                 universo="Residentes 18+", sind="UNION_1", peso="PESOFIN", edad="EDAD",
                 sexo="SEXO", trabaja=("SITLAB", [1]), asal=("EMPREL", [1]), estudios="ESTUDIOS",
                 ocupacion="OCUPAISCO08", contrato=None, sector="TYPORG", horas="WRKHRS",
                 ingresos="NAT_INC, NAT_RINC", clase="TOPBOT (escala 1-10)"),
    "3490": dict(fecha="2024-12", modo="Telefónica (CATI)", universo="Residentes 18+",
                 sind="ASOCIACIONES_2", peso="PESO", peso_ccaa="PESOCCAA", edad="EDAD",
                 sexo="SEXO", trabaja=("SITLAB", [1]), asal=("RELALAB", [1]),
                 estudios="ESTUDIOS", ocupacion="OCU (CNO11)", contrato=None,
                 sector=None, horas=None, ingresos="INGRESHOG, INGRESOSHOG2", clase="CLASESOCIAL (subjetiva)"),
}

# Códigos de afiliación actual / en el pasado / nunca, según las etiquetas del .sav.
CODIGOS = {
    "3005": dict(actual=[1, 2], pasado=[3, 4], nunca=[5]),
    "3195": dict(actual=[1, 2], pasado=[3, 4], nunca=[5]),
    "3135": dict(actual=[1], pasado=[2], nunca=[3]),
    "3462": dict(actual=[1], pasado=[2], nunca=[3]),
    "3506": dict(actual=[1], pasado=[2], nunca=[3]),
    "3490": dict(actual=[1, 2], pasado=[3], nunca=[4]),
    # 3436: P1A_13 = 1 «menciona sindicatos» entre quienes pertenecen o pertenecieron a
    # alguna asociación (P1 = 1 o 2). No separa actual de pasado.
    "3436": dict(alguna_vez=[1]),
}


def ruta(c: str) -> Path:
    p = RAW / "cis" / c / "datos" / f"{c}.sav"
    return p if p.exists() else RAW / "cis" / c / f"{c}.sav"


def pct(df, var, codigos, peso):
    """Porcentaje (ponderado si hay peso) de `codigos` sobre todas las filas, N.C. incluido,
    que es como publica el CIS sus marginales."""
    w = df[peso] if peso else pd.Series(1.0, index=df.index)
    return 100 * w[df[var].isin(codigos)].sum() / w.sum()


def main():
    inventario, reproduccion = [], []
    for c, e in ESTUDIOS.items():
        p = ruta(c)
        if not p.exists():
            print(f"FALTA {p}: no se sustituye por otro fichero")
            continue
        df, meta = pyreadstat.read_sav(p)
        faltan = [v for v in [e["sind"], e["peso"], e["edad"], e["sexo"], e["trabaja"][0],
                              e["asal"][0], "CCAA"] if v and v not in df]
        if faltan:
            raise SystemExit(f"{c}: faltan variables {faltan}; revisa antes de seguir")

        edad = df[e["edad"]].where(df[e["edad"]].between(18, 120))
        ocup_asal = df[e["trabaja"][0]].isin(e["trabaja"][1]) & df[e["asal"][0]].isin(e["asal"][1])
        u_asal = ocup_asal & edad.between(18, 64)
        cod = CODIGOS[c]
        etiquetas = meta.variable_value_labels.get(e["sind"], {})
        inventario.append({
            "estudio": c, "fecha_campo": e["fecha"], "modo": e["modo"],
            "universo_muestral": e["universo"], "n": len(df),
            "var_sindicato": e["sind"], "etiqueta_var": meta.column_names_to_labels[e["sind"]],
            "categorias": "; ".join(f"{int(k)}={v}" for k, v in etiquetas.items()),
            "peso": e["peso"] or "ninguno", "peso_ccaa": e.get("peso_ccaa", ""),
            "n_asal_18_64": int(u_asal.sum()),
            "n_asal_18_64_cv": int((u_asal & (df["CCAA"] == CV)).sum()),
            "n_cv_18mas": int((df["CCAA"] == CV).sum()),
            "edad": e["edad"], "sexo": e["sexo"],
            "situacion_laboral": e["trabaja"][0], "situacion_profesional": e["asal"][0],
            "estudios": e["estudios"], "ocupacion": e["ocupacion"],
            "contrato": e["contrato"] or "no", "sector": e["sector"] or "no",
            "horas": e["horas"] or "no", "ingresos": e["ingresos"], "clase": e["clase"] or "no",
        })
        for medida, codigos in cod.items():
            fila = {"estudio": c, "medida": medida, "codigos": str(codigos),
                    "peso": e["peso"] or "ninguno",
                    "pct_total_18mas": round(pct(df, e["sind"], codigos, e["peso"]), 1)}
            # En 3436 la base es toda la muestra: P1A_13 vacío (sin asociación) cuenta como «no».
            fila["pct_asal_18_64"] = round(pct(df[u_asal], e["sind"], codigos, e["peso"]), 1)
            reproduccion.append(fila)

    inv = pd.DataFrame(inventario)
    rep = pd.DataFrame(reproduccion)
    TABLAS.mkdir(parents=True, exist_ok=True)
    inv.to_csv(TABLAS / "cis_serie_inventario.csv", index=False)
    rep.to_csv(TABLAS / "cis_serie_reproduccion.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_columns", 30):
        print(inv[["estudio", "fecha_campo", "n", "var_sindicato", "peso",
                   "n_asal_18_64", "n_asal_18_64_cv", "n_cv_18mas"]].to_string(index=False))
        print()
        print(rep.to_string(index=False))


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
