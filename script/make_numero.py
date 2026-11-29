import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Numero

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def T9_Q : __Q__ := 1 / 3
def E9_Q : __Q__ := 9

structure H9 where
  a : __Z__
  b : __Z__
  c : __Z__
  d : __Z__
  e : __Z__
  deriving Repr, DecidableEq

def uno : H9 := ⟨0, 0, 0, 0, 0⟩

def mulH9 (x y : H9) : H9 :=
  ⟨x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d, x.e + y.e⟩

def divH9 (x y : H9) : H9 :=
  ⟨x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d, x.e - y.e⟩

def powH9 (x : H9) (n : __Z__) : H9 :=
  ⟨x.a * n, x.b * n, x.c * n, x.d * n, x.e * n⟩

def aFraccion (x : H9) : __Q__ :=
  ((9 : __Q__) ^ x.a) * (PHI9_Q ^ x.b) * (PI9_Q ^ x.c) * (T9_Q ^ x.d) * (E9_Q ^ x.e)

theorem mulH9_uno_derecho (x : H9) :
    mulH9 x uno = x := by
  cases x
  unfold mulH9 uno
  simp

theorem divH9_mismo (x : H9) :
    divH9 x x = uno := by
  cases x
  unfold divH9 uno
  simp

theorem aFraccion_uno :
    aFraccion uno = 1 := by
  unfold aFraccion uno PHI9_Q PI9_Q T9_Q E9_Q
  norm_num

theorem powH9_cero (x : H9) :
    powH9 x 0 = uno := by
  cases x
  unfold powH9 uno
  simp

end CanonBase9.Numero
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Numero.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Numero.lean escrito")
