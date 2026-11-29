import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Logica

def UMBRAL_DEFECTO : Nat := 4
def MAX_VALOR_V9 : Nat := 8
def CARDINALIDAD_V9 : __Z__ := 9
def PESO_NEUTRO_Q : __Q__ := 4 / 9

def neg9 (a : Nat) : Nat :=
  8 - a

def and9 (a b : Nat) : Nat :=
  min a b

def or9 (a b : Nat) : Nat :=
  max a b

def imp9 (a b : Nat) : Nat :=
  max (neg9 a) b

def iff9 (a b : Nat) : Nat :=
  min (imp9 a b) (imp9 b a)

def esVerdadero (a : Nat) (umbral : Nat := UMBRAL_DEFECTO) : Bool :=
  decide (umbral ≤ a)

theorem neg9_involutiva_en_v9 (a : Nat) (ha : a ≤ 8) :
    neg9 (neg9 a) = a := by
  unfold neg9
  omega

theorem and9_conmutativa (a b : Nat) :
    and9 a b = and9 b a := by
  unfold and9
  exact Nat.min_comm a b

theorem or9_conmutativa (a b : Nat) :
    or9 a b = or9 b a := by
  unfold or9
  exact Nat.max_comm a b

theorem imp9_desde_cero (b : Nat) (hb : b ≤ 8) :
    imp9 0 b = 8 := by
  unfold imp9 neg9
  omega

theorem verdad_umbral_cuatro :
    esVerdadero 4 = true ∧ esVerdadero 3 = false := by
  unfold esVerdadero UMBRAL_DEFECTO
  decide

end CanonBase9.Logica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Logica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Logica.lean escrito")
