import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic
import CanonBase9.Numero

namespace CanonBase9.Operaciones

open CanonBase9.Numero

def desdeEnteroPotencia9 (n : __Z__) : H9 :=
  ⟨n, 0, 0, 0, 0⟩

def multiplicar (x y : H9) : H9 :=
  mulH9 x y

def sumar (x y : H9) : H9 :=
  ⟨x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d, x.e + y.e⟩

def restar (x y : H9) : H9 :=
  divH9 x y

def dividir (x y : H9) : H9 :=
  divH9 x y

theorem multiplicar_conmutativa (x y : H9) :
    multiplicar x y = multiplicar y x := by
  cases x
  cases y
  unfold multiplicar mulH9
  simp [add_comm]

theorem restar_identidad (x : H9) :
    restar x x = uno := by
  exact divH9_mismo x

theorem dividir_equivalente_a_restar (x y : H9) :
    dividir x y = restar x y := by
  rfl

theorem sumar_conmutativa (x y : H9) :
    sumar x y = sumar y x := by
  cases x
  cases y
  unfold sumar
  simp [add_comm]

end CanonBase9.Operaciones
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Operaciones.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Operaciones.lean escrito")
