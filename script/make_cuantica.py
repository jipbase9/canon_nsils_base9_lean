Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Cuantica

def PHI9_Q : {Q} := 16 / 9
def THETA9_Q : {Q} := 324
def F0_Q : {Q} := 81 / 2
def H9_PLANCK : {Q} := 81 / 16
def ALPHA9 : {Q} := 8 / 121

def multComplejo (z1 z2 : {Q} \u00d7 {Q}) : {Q} \u00d7 {Q} :=
  (z1.1 * z2.1 - z1.2 * z2.2, z1.1 * z2.2 + z1.2 * z2.1)

def I9 : {Q} \u00d7 {Q} := (0, 1)
def I9_NEG : {Q} \u00d7 {Q} := (0, -1)
def I9_CUAD : {Q} \u00d7 {Q} := (-1, 0)
def I9_UNIDAD : {Q} \u00d7 {Q} := (1, 0)

def nivelesEnergia (n : {Q}) (k : {Z}) : {Q} :=
  F0_Q * n * (PHI9_Q ^ k)

def nivelesOscilador (n omega : {Q}) (k : {Z}) : {Q} :=
  H9_PLANCK * omega * (n + (1 / 2 : {Q})) * (PHI9_Q ^ k)

def espin (alpha : {Q} := ALPHA9) : {Q} :=
  (1 / 2 : {Q}) * alpha

def entrelazamiento (f1 f2 : {Q}) (k : {Z}) : Prop :=
  f1 = f2 * (PHI9_Q ^ k)

theorem i9_cuadrado :
    multComplejo I9 I9 = I9_CUAD := by
  unfold multComplejo I9 I9_CUAD
  norm_num

theorem i9_cuarta :
    multComplejo (multComplejo I9 I9) (multComplejo I9 I9) = I9_UNIDAD := by
  unfold multComplejo I9 I9_UNIDAD
  norm_num

theorem espin_canonico :
    espin ALPHA9 = 4 / 121 := by
  unfold espin ALPHA9
  norm_num

theorem niveles_energia_k0 (n : {Q}) :
    nivelesEnergia n 0 = (81 / 2 : {Q}) * n := by
  unfold nivelesEnergia F0_Q
  simp

theorem entrelazamiento_reflexivo (f : {Q}) :
    entrelazamiento f f 0 := by
  unfold entrelazamiento
  simp

end CanonBase9.Cuantica
"""

with open("CanonBase9/Cuantica.lean", "w", encoding="utf-8") as f:
    f.write(code)