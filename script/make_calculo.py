Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Calculo

def PHI9_Q : {Q} := 16 / 9
def THETA9_Q : {Q} := 324
def CERO9 : {Q} := 1
def E9_CALC : {Q} := 9
def FACTOR_TRIG : {Q} := 9 / 8
def PASO_9 : {Z} := 36
def H_9 : {Q} := 36

def factorRadial (k : {Z}) : {Q} := PHI9_Q ^ k

def factorAngular (m : {Z}) : {Q} := PHI9_Q ^ m

def reglaCadenaHelicoidal (df_du dg_dtheta : {Q}) (k : {Z}) : {Q} :=
  df_du * dg_dtheta * factorRadial k

def ecuacionDiferencialBasica (C : {Q}) (exp : {Z}) : {Q} :=
  C * (E9_CALC ^ exp)

theorem factor_radial_cero :
    factorRadial 0 = 1 := by
  unfold factorRadial
  simp

theorem factor_radial_uno :
    factorRadial 1 = 16 / 9 := by
  unfold factorRadial PHI9_Q
  norm_num

theorem relacion_radial_angular (m : {Z}) :
    factorRadial (9 * m) = (factorAngular m) ^ 9 := by
  unfold factorRadial factorAngular
  rw [zpow_mul, zpow_comm]
  rfl

theorem regla_cadena_k0 (df_du dg_dtheta : {Q}) :
    reglaCadenaHelicoidal df_du dg_dtheta 0 = df_du * dg_dtheta := by
  unfold reglaCadenaHelicoidal factorRadial
  simp

theorem edo_exp_cero (C : {Q}) :
    ecuacionDiferencialBasica C 0 = C := by
  unfold ecuacionDiferencialBasica
  simp

end CanonBase9.Calculo
"""

with open("CanonBase9/Calculo.lean", "w", encoding="utf-8") as f:
    f.write(code)