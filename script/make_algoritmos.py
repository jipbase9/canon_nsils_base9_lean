Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Algoritmos

def PHI9_Q : {Q} := 16 / 9

def fibonacciDP : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fibonacciDP n + fibonacciDP (n + 1)

def busquedaLinealAux (xs : List {Q}) (objetivo : {Q}) (idx : Int) : Int :=
  match xs with
  | [] => -1
  | x :: rest =>
      if x = objetivo then idx
      else busquedaLinealAux rest objetivo (idx + 1)

def busquedaLineal (xs : List {Q}) (objetivo : {Q}) : Int :=
  busquedaLinealAux xs objetivo 0

def ordenamientoHelicoidal (xs : List {Q}) : List {Q} :=
  xs.mergeSort (fun a b => decide (a ≤ b))

theorem fibonacci_dp_cero :
    fibonacciDP 0 = 0 := by
  rfl

theorem fibonacci_dp_uno :
    fibonacciDP 1 = 1 := by
  rfl

theorem fibonacci_dp_seis :
    fibonacciDP 6 = 8 := by
  decide

theorem busqueda_lineal_vacia (objetivo : {Q}) :
    busquedaLineal [] objetivo = -1 := by
  rfl

theorem busqueda_lineal_encontrada :
    busquedaLineal [10, 20, 30] 20 = 1 := by
  decide

theorem busqueda_lineal_no_encontrada :
    busquedaLineal [10, 20, 30] 99 = -1 := by
  decide

theorem ordenamiento_helicoidal_longitud (xs : List {Q}) :
    (ordenamientoHelicoidal xs).length = xs.length := by
  unfold ordenamientoHelicoidal
  simp

end CanonBase9.Algoritmos
"""

with open("CanonBase9/Algoritmos.lean", "w", encoding="utf-8") as f:
    f.write(code)