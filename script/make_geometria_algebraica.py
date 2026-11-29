import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)
mul_sym = chr(0x00D7)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.GeometriaAlgebraica

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def T9_Q : __Q__ := 1 / 3
def U9_Q : __Q__ := 36
def THETA9_Q : __Q__ := 324

def curvaElipticaCuadrado (x a b : __Q__) : __Q__ :=
  x ^ 3 + a * x + b

def parabolaHelicoidal (a x : __Q__) : __Q__ :=
  a * (x ^ 2)

def hiperbolaHelicoidalCuadrado (a b x : __Q__) : __Q__ :=
  (b ^ 2) * ((x ^ 2) / (a ^ 2) - 1)

def interseccionRectas (a1 b1 c1 a2 b2 c2 : __Q__) : __Q__ __MUL__ __Q__ __MUL__ __Q__ :=
  (b1 * c2 - c1 * b2, c1 * a2 - a1 * c2, a1 * b2 - b1 * a2)

theorem curva_eliptica_origen (a b : __Q__) :
    curvaElipticaCuadrado 0 a b = b := by
  unfold curvaElipticaCuadrado
  ring

theorem parabola_en_origen (a : __Q__) :
    parabolaHelicoidal a 0 = 0 := by
  unfold parabolaHelicoidal
  ring

theorem interseccion_rectas_ejemplo :
    interseccionRectas 1 0 0 0 1 0 = (0, 0, 1) := by
  unfold interseccionRectas
  norm_num

theorem hiperbola_en_vertice (a b : __Q__) (ha : a ≠ 0) :
    hiperbolaHelicoidalCuadrado a b a = 0 := by
  unfold hiperbolaHelicoidalCuadrado
  field_simp [ha]
  ring

end CanonBase9.GeometriaAlgebraica
""".replace("__Q__", q_sym).replace("__Z__", z_sym).replace("__MUL__", mul_sym)

pathlib.Path("CanonBase9/GeometriaAlgebraica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/GeometriaAlgebraica.lean escrito")
