import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Electronica

def E9_ELEC : __Q__ := 9
def V_T_9 : __Q__ := 26 / 1000
def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def leyOhmVoltaje (I R : __Q__) : __Q__ :=
  I * R

def potenciaVI (V I : __Q__) : __Q__ :=
  V * I

def divisorVoltaje (V_in R1 R2 : __Q__) : __Q__ :=
  V_in * R2 / (R1 + R2)

def amplificadorInversor (R_in R_f : __Q__) : __Q__ :=
  -R_f / R_in

def amplificadorNoInversor (R_in R_f : __Q__) : __Q__ :=
  1 + R_f / R_in

def resonanciaLCCuadrado (L C : __Q__) : __Q__ :=
  1 / (L * C)

def factorCalidadCuadrado (R L C : __Q__) : __Q__ :=
  L / ((R ^ 2) * C)

def frecuenciaCorte9 (f_c : __Q__) (k : __Z__) : __Q__ :=
  f_c * (PHI9_Q ^ k)

def impedanciaRC (R C omega : __Q__) : __Q__ × __Q__ :=
  (R, -1 / (omega * C))

def impedanciaRL (R L omega : __Q__) : __Q__ × __Q__ :=
  (R, omega * L)

def rmsCuadrado (V_pico : __Q__) : __Q__ :=
  (V_pico ^ 2) / 2

def picoDesdeRmsCuadrado (V_rms : __Q__) : __Q__ :=
  2 * (V_rms ^ 2)

theorem ohm_potencia_relacion (I R : __Q__) :
    potenciaVI (leyOhmVoltaje I R) I = (I ^ 2) * R := by
  unfold potenciaVI leyOhmVoltaje
  ring

theorem no_inversor_menos_inversor (R_in R_f : __Q__) (h : R_in ≠ 0) :
    amplificadorNoInversor R_in R_f + amplificadorInversor R_in R_f = 1 := by
  unfold amplificadorNoInversor amplificadorInversor
  field_simp [h]
  ring

theorem rms_pico_inversa_ejemplo :
    picoDesdeRmsCuadrado 1 = 2 := by
  unfold picoDesdeRmsCuadrado
  norm_num

theorem resonancia_lc_cuadrado_ejemplo :
    resonanciaLCCuadrado 2 (1 / 2) = 1 := by
  unfold resonanciaLCCuadrado
  norm_num

end CanonBase9.Electronica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Electronica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Electronica.lean escrito")
