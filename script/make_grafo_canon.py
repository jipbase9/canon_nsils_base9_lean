import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.GrafoCanon

structure NodoCanon where
  nombre : String
  valor : __Q__
  frecuencia : Nat
  grado : Nat
  deriving Repr, DecidableEq

structure AristaCanon where
  origen : String
  destino : String
  peso : __Q__
  deriving Repr, DecidableEq

def mismosValores (v1 v2 : __Q__) : Prop :=
  v1 = v2

def gradoTotalPar (nodos : List NodoCanon) : Nat :=
  (nodos.map (fun n => n.grado)).sum

def sumaFrecuencias (nodos : List NodoCanon) : Nat :=
  (nodos.map (fun n => n.frecuencia)).sum

theorem equivalencia_reflexiva (v : __Q__) :
    mismosValores v v := by
  rfl

theorem equivalencia_simetrica (v1 v2 : __Q__) (h : mismosValores v1 v2) :
    mismosValores v2 v1 := by
  exact h.symm

theorem suma_frecuencias_ejemplo :
    sumaFrecuencias [⟨"e9", 9, 10, 3⟩, ⟨"phi9", 16 / 9, 5, 2⟩] = 15 := by
  unfold sumaFrecuencias
  norm_num

theorem grado_total_ejemplo :
    gradoTotalPar [⟨"e9", 9, 10, 3⟩, ⟨"phi9", 16 / 9, 5, 2⟩] = 5 := by
  unfold gradoTotalPar
  norm_num

end CanonBase9.GrafoCanon
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/GrafoCanon.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/GrafoCanon.lean escrito")
