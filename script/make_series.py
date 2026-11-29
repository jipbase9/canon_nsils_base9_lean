import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Series

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36

def fibonacciHelicoidalTerm (n : Nat) : __Q__ :=
  PHI9_Q ^ n

def sucesionGeometricaTerm (a r : __Q__) (n : Nat) : __Q__ :=
  a * (r ^ n)

def sucesionAritmeticaTerm (a d : __Q__) (n : Nat) : __Q__ :=
  a + (n : __Q__) * d

def sumaGeometricaFinita (a r : __Q__) (n : Nat) : __Q__ :=
  a * (1 - r ^ n) / (1 - r)

theorem fibonacci_cero_es_uno :
    fibonacciHelicoidalTerm 0 = 1 := by
  unfold fibonacciHelicoidalTerm
  simp

theorem fibonacci_uno_es_phi9 :
    fibonacciHelicoidalTerm 1 = 16 / 9 := by
  unfold fibonacciHelicoidalTerm PHI9_Q
  norm_num

theorem fibonacci_dos_es_pi9 :
    fibonacciHelicoidalTerm 2 = PI9_Q := by
  unfold fibonacciHelicoidalTerm PHI9_Q PI9_Q
  norm_num

theorem sucesion_aritmetica_en_cero (a d : __Q__) :
    sucesionAritmeticaTerm a d 0 = a := by
  unfold sucesionAritmeticaTerm
  simp

theorem suma_geometrica_un_termino (a r : __Q__) (hr : 1 - r ≠ 0) :
    sumaGeometricaFinita a r 1 = a := by
  unfold sumaGeometricaFinita
  field_simp [hr]
  ring

end CanonBase9.Series
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Series.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Series.lean escrito")
