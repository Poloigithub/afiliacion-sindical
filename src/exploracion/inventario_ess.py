"""Inventario de variables ESS por ronda para España.

Propósito: comprobar qué variables candidatas existen en cada ronda, sus etiquetas,
frecuencias para España y rangos. Sirvió para redactar docs/variables.md.
Entradas: carpeta con los .sav de la ESS (data/raw/ess/sav/) — primer argumento.
Salidas: JSON con el inventario (ruta del segundo argumento) y un resumen por stderr.
Paso del pipeline: 1 (exploración previa; no forma parte de run_pipeline.sh).

Uso:
    .venv/bin/python -I src/exploracion/inventario_ess.py data/raw/ess/sav inventario_ess.json
"""
import json
import sys
from pathlib import Path

import pyreadstat

CAND = ["cntry", "essround", "mbtru", "agea", "gndr", "eisced", "edulvla", "edulvlb",
        "isco08", "iscoco", "wrkctra", "tporgwk", "wkhtot", "wkhct", "emplrel", "emplno",
        "mnactic", "pdwrk", "crpdwk", "region", "regioaes", "regunit", "pspwght", "pweight",
        "anweight", "dweight", "inwyys", "inwyr", "inwyye", "edition", "proddate"]
CATEGORICAS = ("mbtru", "gndr", "eisced", "wrkctra", "tporgwk", "emplrel", "mnactic",
               "pdwrk", "crpdwk", "edulvla", "essround", "edition")
REGIONALES = ("region", "regioaes", "regunit")


def ronda(p: Path) -> float:
    """Ordena ESS1…ESS11 y coloca ESS10SC justo detrás de ESS10."""
    num = p.name[3:].split("e")[0]
    return int(num.replace("SC", "")) + (0.5 if "SC" in num else 0)


def main() -> None:
    carpeta, salida = Path(sys.argv[1]), Path(sys.argv[2])
    res = {}
    for sav in sorted(carpeta.glob("ESS*.sav"), key=ronda):
        _, meta = pyreadstat.read_sav(str(sav), metadataonly=True)
        nombres = set(meta.column_names)
        presentes = [v for v in CAND if v in nombres]
        df, _ = pyreadstat.read_sav(str(sav), usecols=[v for v in presentes if v != "proddate"],
                                    apply_value_formats=False)
        es = df[df["cntry"] == "ES"]
        info = {"n_total": len(df), "n_ES": len(es), "nvars": len(nombres),
                "faltan": [v for v in CAND if v not in nombres], "vars": {}}
        for v in presentes:
            if v in ("cntry", "proddate"):
                continue
            s = es[v]
            d = {"label": meta.column_names_to_labels.get(v)}
            lab = meta.variable_value_labels.get(v)
            if lab:
                d["value_labels"] = {str(k): l for k, l in lab.items()}
            if v in CATEGORICAS:
                d["freq_ES"] = {str(k): int(c) for k, c in s.value_counts(dropna=False).sort_index().items()}
            elif v in REGIONALES:
                d["valores_ES"] = sorted(map(str, s.dropna().unique()))
            else:
                d["desc_ES"] = {"n_valid": int(s.notna().sum()), "min": str(s.min()), "max": str(s.max()),
                                "mean": float(s.mean()) if s.dtype.kind in "fi" else None}
            info["vars"][v] = d
        res[sav.stem] = info
        print(sav.stem, info["n_total"], info["n_ES"], "faltan:", info["faltan"], file=sys.stderr)
    salida.write_text(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
