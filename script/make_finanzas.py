import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Finanzas

def PHI9_Q : __Q__ := 16 / 9

def interesSimple (P r t : __Q__) : __Q__ :=
  P * r * t

def interesCompuestoNat (P r : __Q__) (n : Nat) : __Q__ :=
  P * ((1 + r) ^ n)

def valorPresenteNat (FV r : __Q__) (t : Nat) : __Q__ :=
  FV / ((1 + r) ^ t)

def valorFuturoNat (PV r : __Q__) (t : Nat) : __Q__ :=
  PV * ((1 + r) ^ t)

def capm (tasaLibre beta primaMercado : __Q__) : __Q__ :=
  tasaLibre + beta * primaMercado

def sharpeRatio (rendimiento tasaLibre desviacion : __Q__) : __Q__ :=
  (rendimiento - tasaLibre) / desviacion

def valoracionGordon (D r g : __Q__) : __Q__ :=
  D / (r - g)

def precioBeneficio (precio BPA : __Q__) : __Q__ :=
  precio / BPA

theorem futuro_presente_inversa_nat (PV r : __Q__) (t : Nat) (h : (1 + r) ^ t ≠ 0) :
    valorPresenteNat (valorFuturoNat PV r t) r t = PV := by
  unfold valorPresenteNat valorFuturoNat
  field_simp [h]

theorem interes_simple_cero_tiempo (P r : __Q__) :
    interesSimple P r 0 = 0 := by
  unfold interesSimple
  ring

theorem capm_beta_cero (rf pm : __Q__) :
    capm rf 0 pm = rf := by
  unfold capm
  ring

theorem gordon_ejemplo :
    valoracionGordon 3 (1 / 2) (1 / 4) = 12 := by
  unfold valoracionGordon
  norm_num

end CanonBase9.Finanzas
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Finanzas.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Finanzas.lean escrito")
