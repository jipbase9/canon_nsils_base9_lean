import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Robotica

def THETA9_ROB : __Q__ := 324
def FACTOR_H9 : __Q__ := 16 / 9
def G_9 : __Q__ := 81 / 10
def U9_Q : __Q__ := 36

def cinematicaDiferencial (vL vR L : __Q__) : __Q__ × __Q__ :=
  ((vL + vR) / 2, (vR - vL) / L)

def velocidadMotorDC (V I R Ke : __Q__) : __Q__ :=
  (V - R * I) / Ke

def fuerzaActuadorLineal (P A : __Q__) : __Q__ :=
  P * A

def cinematicaInversa2DCuadrado (x y L1 L2 : __Q__) : __Q__ × __Q__ :=
  let r2 := x ^ 2 + y ^ 2
  let cosT2 := (r2 - L1 ^ 2 - L2 ^ 2) / (2 * L1 * L2)
  (cosT2, 1 - cosT2 ^ 2)

theorem diferencial_velocidad_lineal_simetrica (vL vR L : __Q__) :
    (cinematicaDiferencial vL vR L).1 = (cinematicaDiferencial vR vL L).1 := by
  unfold cinematicaDiferencial
  dsimp
  ring

theorem diferencial_en_reposo (L : __Q__) (hL : L ≠ 0) :
    cinematicaDiferencial 0 0 L = (0, 0) := by
  unfold cinematicaDiferencial
  field_simp [hL]

theorem motor_dc_en_calado (R I Ke : __Q__) (hKe : Ke ≠ 0) :
    velocidadMotorDC (R * I) I R Ke = 0 := by
  unfold velocidadMotorDC
  field_simp [hKe]
  ring

theorem fuerza_actuador_conmutativa (P A : __Q__) :
    fuerzaActuadorLineal P A = fuerzaActuadorLineal A P := by
  unfold fuerzaActuadorLineal
  ring

end CanonBase9.Robotica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Robotica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Robotica.lean escrito")
