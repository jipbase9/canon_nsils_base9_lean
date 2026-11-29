Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Grafo

def reticula36 : List {Z} :=
  [0, 36, 72, 108, 144, 180, 216, 252, 288, 324]

def enReticula36 (ang : {Z}) : Prop :=
  ang ∈ reticula36

def phi9 : {Q} := 16 / 9
def psi9 : {Q} := 3 / 16
def delta9 : {Q} := 229 / 144
def pi9 : {Q} := 256 / 81
def t9 : {Q} := 1 / 3
def e9 : {Q} := 9
def n09 : {Q} := 9 / 10
def f0 : {Q} := 81 / 2
def cs9 : {Q} := 342
def c9 : {Q} := 9
def u9 : {Q} := 36
def theta9 : {Q} := 324

def v9 : {Q} := 9
def h9 : {Q} := 81 / 16
def h09 : {Q} := 1 / 9
def tcmb9 : {Q} := 81 / 4
def pitagoricaAlgebra : {Q} := 80 / 81
def negCero : {Q} := 8
def i9Val : {Q} := 0

theorem longitud_reticula36 :
    reticula36.length = 10 := by
  rfl

theorem paso_36_en_reticula :
    enReticula36 36 := by
  unfold enReticula36 reticula36
  simp

theorem theta9_en_reticula :
    enReticula36 324 := by
  unfold enReticula36 reticula36
  simp

theorem phi9_por_psi9 :
    phi9 * psi9 = 3 / 9 := by
  unfold phi9 psi9
  norm_num

theorem pi9_es_phi9_cuadrado :
    pi9 = phi9 * phi9 := by
  unfold pi9 phi9
  norm_num

theorem pitagorica_estructura_valor :
    pitagoricaAlgebra = 80 / 81 := by
  unfold pitagoricaAlgebra
  rfl

end CanonBase9.Grafo
"""

with open("CanonBase9/Grafo.lean", "w", encoding="utf-8") as f:
    f.write(code)