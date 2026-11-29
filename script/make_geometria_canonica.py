import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.GeometriaCanonica

def CIRCULO_CANONICO : __Q__ := 324
def CIRCULO_EUCLIDIANO : __Q__ := 360
def FACTOR_CANONICO_A_EUCLIDIANO : __Q__ := 10 / 9
def FACTOR_EUCLIDIANO_A_CANONICO : __Q__ := 9 / 10
def PHI9_Q : __Q__ := 16 / 9

def canonicoAEuclidiano (anguloCanonico : __Q__) : __Q__ :=
  anguloCanonico * FACTOR_CANONICO_A_EUCLIDIANO

def euclidianoACanonico (anguloEuclidiano : __Q__) : __Q__ :=
  anguloEuclidiano * FACTOR_EUCLIDIANO_A_CANONICO

def pasoAngularCanonico (nAngulos : __Q__) : __Q__ :=
  CIRCULO_CANONICO / nAngulos

theorem circulo_canonico_a_euclidiano :
    canonicoAEuclidiano CIRCULO_CANONICO = CIRCULO_EUCLIDIANO := by
  unfold canonicoAEuclidiano FACTOR_CANONICO_A_EUCLIDIANO CIRCULO_CANONICO CIRCULO_EUCLIDIANO
  norm_num

theorem euclidiano_a_canonico_circulo :
    euclidianoACanonico CIRCULO_EUCLIDIANO = CIRCULO_CANONICO := by
  unfold euclidianoACanonico FACTOR_EUCLIDIANO_A_CANONICO CIRCULO_EUCLIDIANO CIRCULO_CANONICO
  norm_num

theorem conversion_inversa (ang : __Q__) :
    euclidianoACanonico (canonicoAEuclidiano ang) = ang := by
  unfold euclidianoACanonico canonicoAEuclidiano FACTOR_EUCLIDIANO_A_CANONICO FACTOR_CANONICO_A_EUCLIDIANO
  ring

theorem paso_doce_angulos :
    pasoAngularCanonico 12 = 27 := by
  unfold pasoAngularCanonico CIRCULO_CANONICO
  norm_num

end CanonBase9.GeometriaCanonica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/GeometriaCanonica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/GeometriaCanonica.lean escrito")
