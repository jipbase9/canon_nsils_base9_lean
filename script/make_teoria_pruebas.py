import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TeoriaPruebas

inductive TipoExpr where
  | atomo : String → TipoExpr
  | funcion : TipoExpr → TipoExpr → TipoExpr
  | producto : TipoExpr → TipoExpr → TipoExpr
  | suma : TipoExpr → TipoExpr → TipoExpr

structure SecuenteSimple where
  antecedentes : List String
  consecuentes : List String

def axiomaSecuente (a : String) : SecuenteSimple :=
  { antecedentes := [a], consecuentes := [a] }

def terminoIdentidadQ (x : __Q__) : __Q__ :=
  x

def terminoComposicionQ (f g : __Q__ → __Q__) (x : __Q__) : __Q__ :=
  g (f x)

def terminoAplicacionQ (f : __Q__ → __Q__) (x : __Q__) : __Q__ :=
  f x

theorem identidad_curry_howard {A : Prop} (h : A) : A := by
  exact h

theorem composicion_curry_howard {A B C : Prop} (f : A → B) (g : B → C) (h : A) : C := by
  exact g (f h)

theorem introduccion_conjuncion_ch {A B : Prop} (ha : A) (hb : B) : A ∧ B := by
  exact ⟨ha, hb⟩

theorem eliminacion_conjuncion_izq {A B : Prop} (h : A ∧ B) : A := by
  exact h.1

theorem eliminacion_conjuncion_der {A B : Prop} (h : A ∧ B) : B := by
  exact h.2

theorem composicion_q_coherente (x : __Q__) :
    terminoComposicionQ (fun y => y + 1) (fun y => 2 * y) x = 2 * (x + 1) := by
  unfold terminoComposicionQ
  ring

end CanonBase9.TeoriaPruebas
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TeoriaPruebas.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TeoriaPruebas.lean escrito")
