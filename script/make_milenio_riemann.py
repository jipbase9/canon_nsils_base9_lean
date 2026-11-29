import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false

namespace CanonBase9.MilenioRiemann

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36
def CRIT_BASE_Q : __Q__ := 81 / 4
def ZETA_BASE_Q : __Q__ := 81 / 2

def frecCriticaK (k : Nat) : __Q__ :=
  CRIT_BASE_Q * (PHI9_Q ^ k)

def frecCeroK1 (t9 : __Q__) : __Q__ :=
  ZETA_BASE_Q * t9 * PHI9_Q

theorem relacion_pi9_phi9_cuadrado :
    PI9_Q = PHI9_Q ^ 2 := by
  unfold PI9_Q PHI9_Q
  norm_num

theorem frecuencia_critica_k1_es_u9 :
    frecCriticaK 1 = 36 ∧ frecCriticaK 1 = U9_Q := by
  unfold frecCriticaK CRIT_BASE_Q PHI9_Q U9_Q
  norm_num

theorem conexiones_frecuencia_critica :
    frecCriticaK 1 * 9 = THETA9_Q ∧
    frecCriticaK 1 * 2 = 72 := by
  unfold frecCriticaK CRIT_BASE_Q PHI9_Q THETA9_Q
  norm_num

theorem ceros_primeros_k1 :
    frecCeroK1 1 = 72 ∧
    frecCeroK1 2 = 144 ∧
    frecCeroK1 3 = 216 ∧
    frecCeroK1 4 = 288 := by
  unfold frecCeroK1 ZETA_BASE_Q PHI9_Q
  norm_num

theorem multiplo_de_u9_en_cero (t9 : __Z__) :
    ∃ m : __Z__, frecCeroK1 (t9 : __Q__) = U9_Q * (m : __Q__) := by
  refine ⟨2 * t9, ?_⟩
  unfold frecCeroK1 ZETA_BASE_Q PHI9_Q U9_Q
  push_cast
  ring

end CanonBase9.MilenioRiemann
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MilenioRiemann.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MilenioRiemann.lean escrito")
