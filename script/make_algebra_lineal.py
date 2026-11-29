Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.AlgebraLineal

def PHI9_Q : {Q} := 16 / 9
def U9_Q : {Q} := 36
def THETA9_Q : {Q} := 324
def FACTOR_ROT_9 : {Q} := 9 / 8

def normaHelicoidalCuadrado2 (u1 u2 : {Q}) (k : {Z}) : {Q} :=
  (u1 ^ 2 + u2 ^ 2) * (PHI9_Q ^ (2 * k))

def productoInternoHelicoidal2 (u1 u2 v1 v2 : {Q}) (k : {Z}) : {Q} :=
  (u1 * v1 + u2 * v2) * (PHI9_Q ^ k)

def determinante2x2 (a11 a12 a21 a22 : {Q}) : {Q} :=
  a11 * a22 - a12 * a21

def determinante3x3
    (a11 a12 a13 a21 a22 a23 a31 a32 a33 : {Q}) : {Q} :=
  a11 * (a22 * a33 - a23 * a32)
  - a12 * (a21 * a33 - a23 * a31)
  + a13 * (a21 * a32 - a22 * a31)

theorem determinante_identidad_2x2 :
    determinante2x2 1 0 0 1 = 1 := by
  unfold determinante2x2
  norm_num

theorem determinante_identidad_3x3 :
    determinante3x3 1 0 0 0 1 0 0 0 1 = 1 := by
  unfold determinante3x3
  norm_num

theorem producto_interno_ortogonal_k0 :
    productoInternoHelicoidal2 1 0 0 1 0 = 0 := by
  unfold productoInternoHelicoidal2
  norm_num

theorem norma_cuadrado_k0 (u1 u2 : {Q}) :
    normaHelicoidalCuadrado2 u1 u2 0 = u1 ^ 2 + u2 ^ 2 := by
  unfold normaHelicoidalCuadrado2
  simp

theorem producto_interno_simetrico (u1 u2 v1 v2 : {Q}) (k : {Z}) :
    productoInternoHelicoidal2 u1 u2 v1 v2 k =
      productoInternoHelicoidal2 v1 v2 u1 u2 k := by
  unfold productoInternoHelicoidal2
  ring

end CanonBase9.AlgebraLineal
"""

with open("CanonBase9/AlgebraLineal.lean", "w", encoding="utf-8") as f:
    f.write(code)