import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TeoriaMedida

def PHI9_Q : __Q__ := 16 / 9

def medidaLebesgueIntervalo (a b : __Q__) : __Q__ :=
  b - a

def medidaDiracIndicador (pertenece : Bool) : __Q__ :=
  if pertenece then 1 else 0

def terminoIntegralSimple (a muA : __Q__) : __Q__ :=
  a * muA

theorem medida_lebesgue_vacio (a : __Q__) :
    medidaLebesgueIntervalo a a = 0 := by
  unfold medidaLebesgueIntervalo
  ring

theorem medida_lebesgue_antisimetrica (a b : __Q__) :
    medidaLebesgueIntervalo a b = -medidaLebesgueIntervalo b a := by
  unfold medidaLebesgueIntervalo
  ring

theorem termino_simple_conmutativo (a muA : __Q__) :
    terminoIntegralSimple a muA = terminoIntegralSimple muA a := by
  unfold terminoIntegralSimple
  ring

theorem termino_simple_cero_medida (a : __Q__) :
    terminoIntegralSimple a 0 = 0 := by
  unfold terminoIntegralSimple
  ring

end CanonBase9.TeoriaMedida
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TeoriaMedida.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TeoriaMedida.lean escrito")
