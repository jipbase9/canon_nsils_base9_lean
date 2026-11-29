import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false

namespace CanonBase9.MilenioBSD

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def BASE_FREQ_Q : __Q__ := 81 / 2
def U9_Q : __Q__ := 36

def frecRangoK1 (r9 : __Q__) : __Q__ :=
  BASE_FREQ_Q * r9 * PHI9_Q

def frecRangoDirecta (r9 : __Q__) : __Q__ :=
  72 * r9

theorem relacion_pi9_phi9_cuadrado :
    PI9_Q = PHI9_Q ^ 2 := by
  unfold PI9_Q PHI9_Q
  norm_num

theorem equivalencia_frec_k1_y_72r (r9 : __Q__) :
    frecRangoK1 r9 = frecRangoDirecta r9 := by
  unfold frecRangoK1 frecRangoDirecta BASE_FREQ_Q PHI9_Q
  ring

theorem tabla_rangos_0_a_6 :
    frecRangoK1 0 = 0 ∧
    frecRangoK1 1 = 72 ∧
    frecRangoK1 2 = 144 ∧
    frecRangoK1 3 = 216 ∧
    frecRangoK1 4 = 288 ∧
    frecRangoK1 5 = 360 ∧
    frecRangoK1 6 = 432 := by
  unfold frecRangoK1 BASE_FREQ_Q PHI9_Q
  norm_num

theorem multiplo_de_u9_en_rango (r9 : __Z__) :
    ∃ m : __Z__, frecRangoDirecta (r9 : __Q__) = U9_Q * (m : __Q__) := by
  refine ⟨2 * r9, ?_⟩
  unfold frecRangoDirecta U9_Q
  push_cast
  ring

end CanonBase9.MilenioBSD
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MilenioBSD.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MilenioBSD.lean escrito")
