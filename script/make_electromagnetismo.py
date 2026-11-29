import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)
mul_sym = chr(0x00D7)
neq_sym = chr(0x2260)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Electromagnetismo

def EPSILON_0_9 : __Q__ := 1
def MU_0_9 : __Q__ := 1
def C_9 : __Q__ := 9
def E_9 : __Q__ := 9
def Z_0_9 : __Q__ := 1
def K_E_9 : __Q__ := 1 / 4
def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def fuerzaCoulombBase (q1 q2 r : __Q__) : __Q__ :=
  K_E_9 * q1 * q2 / (r ^ 2)

def campoElectricoBase (q r : __Q__) : __Q__ :=
  K_E_9 * q / (r ^ 2)

def leyGaussFlujo (cargaTotal : __Q__) : __Q__ :=
  cargaTotal / EPSILON_0_9

def femInducida (deltaFlujo deltaT : __Q__) : __Q__ :=
  -deltaFlujo / deltaT

def campoMagneticoOnda (E c : __Q__ := C_9) : __Q__ :=
  E / c

def vectorPoyntingCanonico (Ex Ey Ez Bx By Bz : __Q__) : __Q__ __MUL__ __Q__ __MUL__ __Q__ :=
  ( (Ey * Bz - Ez * By) / MU_0_9
  , (Ez * Bx - Ex * Bz) / MU_0_9
  , (Ex * By - Ey * Bx) / MU_0_9 )

def densidadEnergiaEM (E B : __Q__) : __Q__ :=
  (1 / 2 : __Q__) * EPSILON_0_9 * (E ^ 2) + (1 / 2 : __Q__) * (1 / MU_0_9) * (B ^ 2)

def maxwellAmpere (J dE_dt : __Q__) : __Q__ :=
  MU_0_9 * J + MU_0_9 * EPSILON_0_9 * dE_dt

def leyOhm (V R : __Q__) : __Q__ :=
  V / R

def resonanciaLCCuadrado (L C : __Q__) : __Q__ :=
  1 / (L * C)

def coeficienteReflexion (n1 n2 : __Q__) : __Q__ :=
  ((n1 - n2) / (n1 + n2)) ^ 2

def coeficienteTransmision (n1 n2 : __Q__) : __Q__ :=
  1 - coeficienteReflexion n1 n2

theorem coulomb_unitario_canon :
    fuerzaCoulombBase 2 2 1 = 1 := by
  unfold fuerzaCoulombBase K_E_9
  norm_num

theorem campo_onda_en_luz_canon :
    campoMagneticoOnda 9 C_9 = 1 := by
  unfold campoMagneticoOnda C_9
  norm_num

theorem poynting_ejes_canonicos :
    vectorPoyntingCanonico 1 0 0 0 1 0 = (0, 0, 1) := by
  unfold vectorPoyntingCanonico MU_0_9
  norm_num

theorem resonancia_lc_cuadrado_ejemplo :
    resonanciaLCCuadrado 2 (1 / 2) = 1 := by
  unfold resonanciaLCCuadrado
  norm_num

theorem reflexion_mas_transmision_uno (n1 n2 : __Q__) (_h : n1 + n2 __NEQ__ 0) :
    coeficienteReflexion n1 n2 + coeficienteTransmision n1 n2 = 1 := by
  unfold coeficienteTransmision coeficienteReflexion
  ring

end CanonBase9.Electromagnetismo
""".replace("__Q__", q_sym).replace("__Z__", z_sym).replace("__MUL__", mul_sym).replace("__NEQ__", neq_sym)

pathlib.Path("CanonBase9/Electromagnetismo.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Electromagnetismo.lean escrito")
