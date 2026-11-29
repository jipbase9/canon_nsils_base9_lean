import glob
import os

files = sorted(glob.glob("CanonBase9/*.lean"))
if os.path.exists("CanonBase9.lean"):
    files.append("CanonBase9.lean")

header_opts = """set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false
"""

for path in files:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    if "set_option linter.style.header false" in content:
        continue

    lines = content.splitlines()
    imports = [ln for ln in lines if ln.startswith("import ")]
    rest = [ln for ln in lines if not ln.startswith("import ")]

    mod_name = os.path.splitext(os.path.basename(path))[0]
    doc = f"/-!\nMódulo `{mod_name}` del framework Canon Base 9 en aritmética exacta.\n-/\n"

    new_content = "\n".join(imports) + "\n\n" + header_opts + "\n" + doc + "\n" + "\n".join(rest).lstrip("\n") + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Limpio:", path)
