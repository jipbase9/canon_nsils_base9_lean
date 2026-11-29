import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)
mul_sym = chr(0x00D7)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Geometria

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def T9_Q : __Q__ := 1 / 3
def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36

def espiralLogaritmicaPaso (r0 : __Q__) (k : __Z__) : __Q__ :=
  r0 * (PHI9_Q ^ k)

def distanciaHelicoidalCuadrado (r1 theta1 z1 r2 theta2 z2 : __Q__) : __Q__ :=
  (r2 - r1) ^ 2 + (r2 * theta2 - r1 * theta1) ^ 2 + (z2 - z1) ^ 2

def cuadraturaCirculo (diametro : __Q__) : __Q__ :=
  diametro * 8 / 9

def triseccionAngulo (L1 : __Q__) : __Q__ :=
  L1 * T9_Q

def duplicacionCubo (L1 : __Q__) : __Q__ :=
  L1 * PHI9_Q

def pitagorasHelicoidalCuadrado (a9 b9 : __Q__) (k : __Z__) : __Q__ :=
  a9 ^ 2 + (b9 ^ 2) * (PHI9_Q ^ (2 * k))

def sumaAngulosTriangulo (cerrado : Bool) (k : __Z__) : __Q__ :=
  (if cerrado then THETA9_Q else THETA9_Q / 2) * (PHI9_Q ^ k)

def areaCirculoHelicoidal (diametro : __Q__) : __Q__ :=
  PI9_Q * ((diametro / 2) ^ 2)

theorem cuadratura_diametro_nueve :
    cuadraturaCirculo 9 = 8 := by
  unfold cuadraturaCirculo
  norm_num

theorem triseccion_por_tres (L1 : __Q__) :
    triseccionAngulo (3 * L1) = L1 := by
  unfold triseccionAngulo T9_Q
  ring

theorem espiral_paso_cero (r0 : __Q__) :
    espiralLogaritmicaPaso r0 (0 : __Z__) = r0 := by
  unfold espiralLogaritmicaPaso
  simp

theorem triangulo_cerrado_k_cero :
    sumaAngulosTriangulo true (0 : __Z__) = 324 := by
  unfold sumaAngulosTriangulo THETA9_Q
  simp
  norm_num

end CanonBase9.Geometria
""".replace("__Q__", q_sym).replace("__Z__", z_sym).replace("__MUL__", mul_sym)

pathlib.Path("CanonBase9/Geometria.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Geometria.lean escrito")
