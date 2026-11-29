import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.RaicesCanonicas

def PRECISION_DEFECTO : Nat := 9 ^ 6
def PRECISION_ALTA : Nat := 9 ^ 9
def PHI9_Q : __Q__ := 16 / 9

def potenciaEntera (base : __Q__) (k : Nat) : __Q__ :=
  base ^ k

def potenciaRacionalEntera (base : __Q__) (p : Nat) : __Q__ :=
  base ^ p

theorem precision_defecto_valor :
    PRECISION_DEFECTO = 531441 := by
  unfold PRECISION_DEFECTO
  norm_num

theorem precision_alta_valor :
    PRECISION_ALTA = 387420489 := by
  unfold PRECISION_ALTA
  norm_num

theorem raiz_cuadrada_16_exacta :
    (4 : __Q__) ^ 2 = 16 := by
  norm_num

theorem raiz_cubica_27_exacta :
    (3 : __Q__) ^ 3 = 27 := by
  norm_num

theorem phi9_cuadrado_valor :
    potenciaEntera PHI9_Q 2 = 256 / 81 := by
  unfold potenciaEntera PHI9_Q
  norm_num

end CanonBase9.RaicesCanonicas
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/RaicesCanonicas.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/RaicesCanonicas.lean escrito")
