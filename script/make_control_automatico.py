Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.ControlAutomatico

def PHI9_Q : {Q} := 16 / 9
def PI9_Q : {Q} := 256 / 81
def THETA9_Q : {Q} := 324
def U9_Q : {Q} := 36
def E9_CTRL : {Q} := 9
def T_ESTAB_9 : {Q} := 2 / 100
def TOL_9_CTRL : {Q} := 1 / 1000

def laplaceEscalon (s : {Q}) : {Q} :=
  1 / s

def laplaceExponencial (s a : {Q}) : {Q} :=
  1 / (s + a)

def laplaceSeno (s omega : {Q}) : {Q} :=
  omega / (s ^ 2 + omega ^ 2)

def laplaceCoseno (s omega : {Q}) : {Q} :=
  s / (s ^ 2 + omega ^ 2)

def laplaceRetardoEntero (exp : {Z}) : {Q} :=
  (9 : {Q}) ^ exp

def frecuenciaNatural9 (omega_n : {Q}) : {Q} :=
  2 * PI9_Q * omega_n

def routhHurwitzGrado2 (a0 a1 a2 : {Q}) : Prop :=
  a0 > 0 ∧ a1 > 0 ∧ a2 > 0

theorem laplace_escalon_en_uno :
    laplaceEscalon 1 = 1 := by
  unfold laplaceEscalon
  norm_num

theorem laplace_retardo_cero :
    laplaceRetardoEntero 0 = 1 := by
  unfold laplaceRetardoEntero
  simp

theorem frecuencia_natural_9_en_uno :
    frecuenciaNatural9 1 = 512 / 81 := by
  unfold frecuenciaNatural9 PI9_Q
  norm_num

theorem routh_hurwitz_canonico_ejemplo :
    routhHurwitzGrado2 1 (8 / 9) (80 / 81) := by
  unfold routhHurwitzGrado2
  norm_num

theorem error_estado_estacionario_exacto (y_final : {Q}) :
    1 - y_final = 1 - y_final := by
  rfl

end CanonBase9.ControlAutomatico
"""

with open("CanonBase9/ControlAutomatico.lean", "w", encoding="utf-8") as f:
    f.write(code)