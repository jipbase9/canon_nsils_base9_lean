import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.EcuacionesParciales

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def factorHelicoidal (m : __Z__) : __Q__ :=
  PHI9_Q ^ m

def razonDifusion (alpha dt dx : __Q__) : __Q__ :=
  alpha * dt / (dx ^ 2)

def pasoCalorPunto (u_left u_curr u_right r factor : __Q__) : __Q__ :=
  u_curr + r * (u_right - 2 * u_curr + u_left) * factor

def promedioLaplacePunto (u_up u_down u_right u_left : __Q__) : __Q__ :=
  (1 / 4 : __Q__) * (u_up + u_down + u_right + u_left)

theorem factor_helicoidal_cero :
    factorHelicoidal 0 = 1 := by
  unfold factorHelicoidal
  simp

theorem factor_helicoidal_uno :
    factorHelicoidal 1 = 16 / 9 := by
  unfold factorHelicoidal PHI9_Q
  norm_num

theorem laplace_promedio_uniforme :
    promedioLaplacePunto 4 4 4 4 = 4 := by
  unfold promedioLaplacePunto
  norm_num

theorem calor_paso_estacionario :
    pasoCalorPunto 3 3 3 (1 / 2) (16 / 9) = 3 := by
  unfold pasoCalorPunto
  norm_num

end CanonBase9.EcuacionesParciales
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/EcuacionesParciales.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/EcuacionesParciales.lean escrito")
