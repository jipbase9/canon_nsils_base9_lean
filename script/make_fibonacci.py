import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Fibonacci

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def F0_Q : __Q__ := 81 / 2

def fibonacciHelicoidal (n : Nat) : __Q__ :=
  PHI9_Q ^ n

def fibonacciBinet (n : Nat) : __Q__ :=
  PHI9_Q ^ n

def fibonacciInversa (n : Nat) : __Q__ :=
  F0_Q * (PHI9_Q ^ n)⁻¹

theorem fibonacci_cero :
    fibonacciHelicoidal 0 = 1 := by
  unfold fibonacciHelicoidal
  simp

theorem fibonacci_uno :
    fibonacciHelicoidal 1 = 16 / 9 := by
  unfold fibonacciHelicoidal PHI9_Q
  norm_num

theorem fibonacci_dos_es_pi9 :
    fibonacciHelicoidal 2 = PI9_Q := by
  unfold fibonacciHelicoidal PHI9_Q PI9_Q
  norm_num

theorem fibonacci_binet_equivale (n : Nat) :
    fibonacciBinet n = fibonacciHelicoidal n := by
  rfl

theorem fibonacci_multiplicativa (m n : Nat) :
    fibonacciHelicoidal (m + n) = fibonacciHelicoidal m * fibonacciHelicoidal n := by
  unfold fibonacciHelicoidal
  exact pow_add PHI9_Q m n

theorem fibonacci_inversa_cero :
    fibonacciInversa 0 = 81 / 2 := by
  unfold fibonacciInversa F0_Q
  norm_num

end CanonBase9.Fibonacci
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Fibonacci.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Fibonacci.lean escrito")
