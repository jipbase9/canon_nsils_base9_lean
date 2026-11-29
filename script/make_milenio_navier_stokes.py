import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false

namespace CanonBase9.MilenioNavierStokes

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def THETA9_Q : __Q__ := 324
def RHO9_Q : __Q__ := 9
def MU9_Q : __Q__ := 9
def G9_Q : __Q__ := 9
def SOBOLEV_C9_Q : __Q__ := 1 / 324

def tiempoExistenciaK (norma_sq : __Q__) (k : Nat) : __Q__ :=
  (1 / norma_sq) * (PHI9_Q ^ k)

def frecDisipacionK (mu rho L_sq : __Q__) (k : Nat) : __Q__ :=
  (mu / (rho * L_sq)) * (PHI9_Q ^ k)

theorem relacion_pi9_phi9_cuadrado :
    PI9_Q = PHI9_Q ^ 2 := by
  unfold PI9_Q PHI9_Q
  norm_num

theorem constante_sobolev_inverso_theta9 :
    SOBOLEV_C9_Q = 1 / THETA9_Q := by
  unfold SOBOLEV_C9_Q THETA9_Q
  norm_num

theorem tiempo_existencia_k1 (norma_sq : __Q__) :
    tiempoExistenciaK norma_sq 1 = (1 / norma_sq) * (16 / 9) := by
  unfold tiempoExistenciaK PHI9_Q
  ring

theorem escalas_frecuenciales_navier :
    ((81 : __Q__) / 2) = 40.5 ∧
    ((81 : __Q__) / 2) * 2 = 81 ∧
    ((81 : __Q__) / 2) * 8 = THETA9_Q ∧
    ((81 : __Q__) / 2) * 32 = 1296 := by
  unfold THETA9_Q
  norm_num

theorem reynolds_en_fluidos_base9 (v L : __Q__) :
    (RHO9_Q * v * L) / MU9_Q = v * L := by
  unfold RHO9_Q MU9_Q
  ring

end CanonBase9.MilenioNavierStokes
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MilenioNavierStokes.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MilenioNavierStokes.lean escrito")
