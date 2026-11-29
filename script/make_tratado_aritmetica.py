import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TratadoAritmetica

def PI9_Q : __Q__ := 256 / 81
def PHI9_Q : __Q__ := 16 / 9
def T9_Q : __Q__ := 1 / 3
def CS9_Q : __Q__ := 342

def digitoValidoBase9 (d : __Z__) : Prop :=
  0 ≤ d ∧ d ≤ 8

def expandirBase9TresCifras (c2 c1 c0 : __Z__) : __Z__ :=
  c2 * (9 ^ 2) + c1 * 9 + c0

def raizDigitalMod8 (a : __Z__) : __Z__ :=
  a % 8

theorem expansion_123_base9_es_102 :
    expandirBase9TresCifras 1 2 3 = 102 := by
  unfold expandirBase9TresCifras
  norm_num

theorem suma_123_y_456_base9_en_base10 :
    expandirBase9TresCifras 1 2 3 + expandirBase9TresCifras 4 5 6 =
      expandirBase9TresCifras 5 8 0 := by
  unfold expandirBase9TresCifras
  norm_num

theorem resta_456_menos_123_base9 :
    expandirBase9TresCifras 4 5 6 - expandirBase9TresCifras 1 2 3 =
      expandirBase9TresCifras 3 3 3 := by
  unfold expandirBase9TresCifras
  norm_num

theorem cierre_y_distributividad_q (a b c : __Q__) :
    a * (b + c) = a * b + a * c ∧ a + b = b + a ∧ a - a = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · ring
  · ring
  · ring

theorem inverso_multiplicativo_q (b : __Q__) (hb : b ≠ 0) :
    b * b⁻¹ = 1 := by
  field_simp [hb]

theorem unidad_cierre_9_y_cs9 :
    ((9 : __Q__) * 1 = 9) ∧ CS9_Q = 342 := by
  unfold CS9_Q
  norm_num

end CanonBase9.TratadoAritmetica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TratadoAritmetica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TratadoAritmetica.lean escrito")
