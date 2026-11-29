import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.EcuacionesDiferenciales

def PHI9_Q : __Q__ := 16 / 9
def E9_Q : __Q__ := 9
def PASO_9_Z : __Z__ := 36
def THETA9_Z : __Z__ := 324

def factorRadial (k : __Z__) : __Q__ :=
  PHI9_Q ^ k

def factorAngular (m : __Z__) : __Q__ :=
  PHI9_Q ^ m

def pasoEuler (y dy factor : __Q__) (h : __Q__ := 36) : __Q__ :=
  y + h * dy * factor

def solucionBasica (y0 : __Q__) (exponente9 : __Z__) : __Q__ :=
  y0 * (E9_Q ^ exponente9)

theorem factor_radial_cero :
    factorRadial 0 = 1 := by
  unfold factorRadial
  simp

theorem factor_radial_uno :
    factorRadial 1 = 16 / 9 := by
  unfold factorRadial PHI9_Q
  norm_num

theorem factor_angular_dos :
    factorAngular 2 = 256 / 81 := by
  unfold factorAngular PHI9_Q
  norm_num

theorem paso_euler_canon_ejemplo :
    pasoEuler 1 1 (factorRadial 1) 1 = 25 / 9 := by
  unfold pasoEuler factorRadial PHI9_Q
  norm_num

theorem solucion_basica_un_paso_nueve :
    solucionBasica 2 1 = 18 := by
  unfold solucionBasica E9_Q
  norm_num

end CanonBase9.EcuacionesDiferenciales
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/EcuacionesDiferenciales.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/EcuacionesDiferenciales.lean escrito")
