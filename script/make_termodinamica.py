import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Termodinamica

def R_9 : __Q__ := 81 / 16
def K_B_9 : __Q__ := 81 / 16
def SIGMA_9 : __Q__ := 9 / 8
def CERO_9 : __Q__ := 1
def T_REF_9 : __Q__ := 18
def E9_Q : __Q__ := 9
def PHI9_Q : __Q__ := 16 / 9

def primeraLey (q w : __Q__) : __Q__ :=
  q - w

def segundaLeyEntropia (q t : __Q__) : __Q__ :=
  q / t

def terceraLey : __Q__ :=
  CERO_9

def energiaInternaGasIdeal (n cv t : __Q__) : __Q__ :=
  n * cv * t

def entalpia (u p v : __Q__) : __Q__ :=
  u + p * v

def procesoIsotermo (p1 v1 v2 : __Q__) : __Q__ :=
  p1 * v1 / v2

def procesoIsocoro (p1 t1 t2 : __Q__) : __Q__ :=
  p1 * t2 / t1

def procesoIsobaro (v1 t1 t2 : __Q__) : __Q__ :=
  v1 * t2 / t1

def conduccionCalor (k a dT dx : __Q__) : __Q__ :=
  k * a * dT / dx

def conveccionCalor (h a dT : __Q__) : __Q__ :=
  h * a * dT

def radiacionStefanBoltzmann (epsilon a t : __Q__) : __Q__ :=
  epsilon * SIGMA_9 * a * t ^ 4

def energiaLibreHelmholtz (u t s : __Q__) : __Q__ :=
  u - t * s

def energiaLibreGibbs (h t s : __Q__) : __Q__ :=
  h - t * s

def entalpiaLibre (g t s : __Q__) : __Q__ :=
  g + t * s

def potencialGranCanonico (u t s mu n : __Q__) : __Q__ :=
  u - t * s - mu * n

theorem tercera_ley_vale_uno :
    terceraLey = 1 := by
  unfold terceraLey CERO_9
  norm_num

theorem entalpia_libre_inversa_gibbs (h t s : __Q__) :
    entalpiaLibre (energiaLibreGibbs h t s) t s = h := by
  unfold entalpiaLibre energiaLibreGibbs
  ring

theorem proceso_isotermo_identidad (p1 v1 : __Q__) (hv : v1 ≠ 0) :
    procesoIsotermo p1 v1 v1 = p1 := by
  unfold procesoIsotermo
  field_simp [hv]

theorem conveccion_lineal_en_delta_t (h a dT1 dT2 : __Q__) :
    conveccionCalor h a (dT1 + dT2) = conveccionCalor h a dT1 + conveccionCalor h a dT2 := by
  unfold conveccionCalor
  ring

end CanonBase9.Termodinamica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Termodinamica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Termodinamica.lean escrito")
