import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false

namespace CanonBase9.MilenioHodge

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def BASE_FREQ_Q : __Q__ := 81 / 2
def U9_Q : __Q__ := 36

def frecHodgeK (p q : __Q__) (k : Nat) : __Q__ :=
  BASE_FREQ_Q * (p + q) * (PHI9_Q ^ k)

def frecHodgeK1 (p q : __Q__) : __Q__ :=
  72 * (p + q)

theorem relacion_pi9_phi9_cuadrado :
    PI9_Q = PHI9_Q ^ 2 := by
  unfold PI9_Q PHI9_Q
  norm_num

theorem equivalencia_frec_hodge_k1 (p q : __Q__) :
    frecHodgeK p q 1 = frecHodgeK1 p q := by
  unfold frecHodgeK frecHodgeK1 BASE_FREQ_Q PHI9_Q
  ring

theorem tabla_clases_pp_k1 :
    frecHodgeK 1 1 1 = 144 ∧
    frecHodgeK 2 2 1 = 288 ∧
    frecHodgeK 3 3 1 = 432 ∧
    frecHodgeK 4 4 1 = 576 ∧
    frecHodgeK 5 5 1 = 720 := by
  unfold frecHodgeK BASE_FREQ_Q PHI9_Q
  norm_num

theorem multiplo_de_u9_en_clase_pp (m : __Z__) :
    ∃ k_u9 : __Z__, frecHodgeK1 (m : __Q__) (m : __Q__) = U9_Q * (k_u9 : __Q__) := by
  refine ⟨4 * m, ?_⟩
  unfold frecHodgeK1 U9_Q
  push_cast
  ring

end CanonBase9.MilenioHodge
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MilenioHodge.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MilenioHodge.lean escrito")
