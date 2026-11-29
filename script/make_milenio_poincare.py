import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false

namespace CanonBase9.MilenioPoincare

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36
def BASE_S3_Q : __Q__ := 243 / 2

def frecEsferaS3K (k : Nat) : __Q__ :=
  BASE_S3_Q * (PHI9_Q ^ k)

def frecCirugiaK (n : __Q__) (k : Nat) : __Q__ :=
  (81 / 2) * n * (PHI9_Q ^ k)

theorem relacion_pi9_phi9_cuadrado :
    PI9_Q = PHI9_Q ^ 2 := by
  unfold PI9_Q PHI9_Q
  norm_num

theorem esfera_s3_k1_es_216 :
    frecEsferaS3K 1 = 216 := by
  unfold frecEsferaS3K BASE_S3_Q PHI9_Q
  norm_num

theorem verificacion_216_s3 :
    frecEsferaS3K 1 = 6 * U9_Q ∧
    frecEsferaS3K 1 * (3 / 2) = THETA9_Q ∧
    frecEsferaS3K 1 = ((6 : __Q__) ^ 3) ∧
    ((6 : __Q__) ^ 3) = ((2 : __Q__) ^ 3) * ((3 : __Q__) ^ 3) := by
  unfold frecEsferaS3K BASE_S3_Q PHI9_Q U9_Q THETA9_Q
  norm_num

theorem multiplo_de_u9_en_s3 (m : __Z__) :
    ∃ k_u9 : __Z__, frecEsferaS3K 1 * (m : __Q__) = U9_Q * (k_u9 : __Q__) := by
  refine ⟨6 * m, ?_⟩
  have h216 : frecEsferaS3K 1 = 216 := by
    unfold frecEsferaS3K BASE_S3_Q PHI9_Q
    norm_num
  rw [h216]
  unfold U9_Q
  push_cast
  ring

end CanonBase9.MilenioPoincare
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MilenioPoincare.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MilenioPoincare.lean escrito")
