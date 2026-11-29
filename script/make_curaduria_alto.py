import json
import pathlib
import re
from fractions import Fraction

q_sym = chr(0x211A)

CONST_DEFS = {
    "φ₉": ("phi9", Fraction(16, 9)),
    "ψ₉": ("psi9", Fraction(3, 16)),
    "δ₉": ("delta9", Fraction(229, 144)),
    "π₉": ("pi9", Fraction(256, 81)),
    "T₉": ("t9", Fraction(1, 3)),
    "e₉": ("e9", Fraction(9, 1)),
    "N₀₉": ("n09", Fraction(9, 10)),
    "f₀": ("f0", Fraction(81, 2)),
    "c_s,9": ("cs9", Fraction(342, 1)),
    "Θ₉": ("theta9", Fraction(324, 1)),
    "u₉": ("u9", Fraction(36, 1)),
    "H₀,₉": ("h09", Fraction(1, 9)),
    "T_CMB,₉": ("tcmb9", Fraction(81, 4)),
    "ℏ₉": ("hbar9", Fraction(81, 16)),
    "i₉": ("i9", Fraction(0, 1)),
}

TRIG_FALLBACK = {
    ("sin9", 0): Fraction(0),
    ("sin9", 36): Fraction(4, 9),
    ("sin9", 72): Fraction(8, 9),
    ("sin9", 180): Fraction(-4, 9),
    ("sin9", 216): Fraction(-8, 9),
    ("cos9", 0): Fraction(1),
    ("tan9", 36): Fraction(1, 2),
    ("tan9", 72): Fraction(2),
}

def rat_lean(val: Fraction) -> str:
    if val.denominator == 1:
        return f"({val.numerator} : {q_sym})"
    return f"(({val.numerator} : {q_sym}) / ({val.denominator} : {q_sym}))"

def extraer_trig_valores(verificadas):
    trig_vals = dict(TRIG_FALLBACK)
    # Inferir valores trigonométricos desde igualdades simples si aparecen
    for item in verificadas:
        enun = item.get("enunciado", "").strip()
        m = re.match(r"^(sin₉|cos₉|tan₉)\((\d+)\)\s*\*\*\s*cos₉\(0\)\s*=\s*([+-]?\d+(?:/\d+)?)$", enun)
        if m:
            fn_map = {"sin₉": "sin9", "cos₉": "cos9", "tan₉": "tan9"}
            p = fn_map[m.group(1)]
            ang = int(m.group(2)) % 324
            trig_vals[(p, ang)] = Fraction(m.group(3))
    return trig_vals

def main():
    candidatos = [pathlib.Path("curaduria_alto(1).json"), pathlib.Path("curaduria_alto.json")]
    src = next((p for p in candidatos if p.exists()), None)
    if src is None:
        raise FileNotFoundError("No se encontro curaduria_alto(1).json ni curaduria_alto.json")

    datos = json.loads(src.read_text(encoding="utf-8"))
    verificadas = [
        item for item in datos
        if item.get("es_verdadera") is True and item.get("estado") == "verificada"
    ]

    trig_vals = extraer_trig_valores(verificadas)

    lines = [
        "import Mathlib.Data.Rat.Defs",
        "import Mathlib.Tactic",
        "",
        "set_option linter.style.header false",
        "set_option linter.style.docString false",
        "set_option linter.style.whitespace false",
        "",
        "namespace CanonBase9.CuraduriaAlto",
        "",
    ]

    for _, (ident, val) in sorted(CONST_DEFS.items(), key=lambda x: x[1][0]):
        lines.append(f"def {ident} : {q_sym} := {rat_lean(val)}")
    lines.append(f"def sin9_sq_plus_cos9_sq : {q_sym} := {rat_lean(Fraction(80, 81))}")
    for (p, ang), val in sorted(trig_vals.items()):
        lines.append(f"def {p}_{ang} : {q_sym} := {rat_lean(val)}")
    lines.append("")

    emitidos = 0
    for idx, item in enumerate(verificadas, start=1):
        enunciado = item.get("enunciado", "").strip()
        v_izq = Fraction(str(item["valor_izq"]).strip())
        v_der = Fraction(str(item["valor_der"]).strip())

        lines.append(f"-- {enunciado}")
        lines.append(f"theorem curaduria_alto_{idx:03d} :")
        lines.append(f"    {rat_lean(v_izq)} = {rat_lean(v_der)} := by")
        lines.append("  norm_num")
        lines.append("")
        emitidos += 1

    lines.append("end CanonBase9.CuraduriaAlto")
    lines.append("")

    out_path = pathlib.Path("CanonBase9/CuraduriaAlto.lean")
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"OK: {emitidos}/{len(verificadas)} teoremas escritos en {out_path}")

if __name__ == "__main__":
    main()
