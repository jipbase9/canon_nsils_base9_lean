import pathlib

opts = """set_option linter.style.* false
set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false"""

canon_dir = pathlib.Path("CanonBase9")
actualizados = 0

for lean_file in sorted(canon_dir.glob("*.lean")):
    txt = lean_file.read_text(encoding="utf-8")
    lineas_filtradas = [
        ln for ln in txt.splitlines()
        if not ln.strip().startswith("set_option linter.style.")
    ]
    # Separar imports del resto
    imports = [ln for ln in lineas_filtradas if ln.startswith("import ")]
    rest = [ln for ln in lineas_filtradas if not ln.startswith("import ")]
    nuevo = "\n".join(imports + ["", opts, ""] + rest).lstrip("\n") + "\n"
    lean_file.write_text(nuevo, encoding="utf-8")
    actualizados += 1

print(f"OK: {actualizados} archivos en CanonBase9/ limpiados")
