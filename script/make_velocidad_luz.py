import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.VelocidadLuz

def C9_Q : __Q__ := 9
def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36
def N09_Q : __Q__ := 9 / 10
def H9_Q : __Q__ := 81 / 16

def velocidadLuzCuadrado : __Q__ :=
  C9_Q * C9_Q

def tiempoViajeLuz (d9 : __Q__) : __Q__ :=
  d9 / C9_Q

def distanciaViajeLuz (t9 : __Q__) : __Q__ :=
  C9_Q * t9

def longitudOndaLuz (f9 : __Q__) : __Q__ :=
  C9_Q / f9

def factorLorentzCuadrado (v9 : __Q__) : __Q__ :=
  1 / (1 - (v9 * v9) / (C9_Q * C9_Q))

def energiaReposo (m9 : __Q__) : __Q__ :=
  m9 * C9_Q * C9_Q

def energiaTotalCuadrado (m9 v9 : __Q__) : __Q__ :=
  factorLorentzCuadrado v9 * m9 * m9 * C9_Q * C9_Q * C9_Q * C9_Q

def momentoCuadrado (m9 v9 : __Q__) : __Q__ :=
  factorLorentzCuadrado v9 * m9 * m9 * v9 * v9

def energiaFoton (f9 : __Q__) : __Q__ :=
  H9_Q * f9

theorem c9_coherente_con_parametros :
    THETA9_Q / 36 = C9_Q ∧ 10 * N09_Q = C9_Q ∧ U9_Q / 4 = C9_Q := by
  unfold THETA9_Q N09_Q U9_Q C9_Q
  norm_num

theorem c9_cuadrado_vale_81 :
    velocidadLuzCuadrado = 81 := by
  unfold velocidadLuzCuadrado C9_Q
  norm_num

theorem tiempo_y_distancia_luz_inversos (t9 : __Q__) :
    tiempoViajeLuz (distanciaViajeLuz t9) = t9 := by
  unfold tiempoViajeLuz distanciaViajeLuz C9_Q
  norm_num

theorem energia_reposo_unidad :
    energiaReposo 1 = 81 := by
  unfold energiaReposo C9_Q
  norm_num

end CanonBase9.VelocidadLuz
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/VelocidadLuz.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/VelocidadLuz.lean escrito")
