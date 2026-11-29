import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TeoriaInformacion

def PHI9_Q : __Q__ := 16 / 9

def razonCompresion (tamOriginal tamComprimido : __Q__) : __Q__ :=
  tamOriginal / tamComprimido

def redundancia (entropia longitudMedia : __Q__) : __Q__ :=
  longitudMedia - entropia

theorem redundancia_nula_si_igual (h : __Q__) :
    redundancia h h = 0 := by
  unfold redundancia
  ring

theorem redundancia_aditiva_en_longitud (entropia lBase deltaL : __Q__) :
    redundancia entropia (lBase + deltaL) = redundancia entropia lBase + deltaL := by
  unfold redundancia
  ring

theorem razon_compresion_identidad (tam : __Q__) (htam : tam ≠ 0) :
    razonCompresion tam tam = 1 := by
  unfold razonCompresion
  field_simp [htam]

theorem razon_compresion_coherente (tamComprimido r : __Q__) (h : tamComprimido ≠ 0) :
    razonCompresion (r * tamComprimido) tamComprimido = r := by
  unfold razonCompresion
  field_simp [h]

end CanonBase9.TeoriaInformacion
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TeoriaInformacion.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TeoriaInformacion.lean escrito")
