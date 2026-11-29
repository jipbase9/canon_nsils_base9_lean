import pathlib

canon_dir = pathlib.Path("CanonBase9")
limpiados = 0

for lean_file in sorted(canon_dir.glob("*.lean")):
    txt = lean_file.read_text(encoding="utf-8")
    if "linter.style.*" in txt:
        lineas = [ln for ln in txt.splitlines() if ln.strip() != "set_option linter.style.* false"]
        lean_file.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        limpiados += 1

print(f"OK: {limpiados} archivos limpiados de linter.style.*")
