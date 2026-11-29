import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Colores

def NIVELES_RGB9 : __Z__ := 9
def THETA9_Q : __Q__ := 324
def PHI9_Q : __Q__ := 16 / 9

structure ColorRGB9 where
  r : __Q__
  g : __Q__
  b : __Q__
  deriving DecidableEq, Repr

def canalRGB9aRGB10 (c9 : __Q__) : __Q__ :=
  c9 * 255 / 8

def mezclarCanal9 (c1 c2 : __Q__) (k : Nat) : __Q__ :=
  (c1 + c2) * (PHI9_Q ^ k) / 2

def mezclarColor9 (u v : ColorRGB9) (k : Nat) : ColorRGB9 :=
  { r := mezclarCanal9 u.r v.r k
  , g := mezclarCanal9 u.g v.g k
  , b := mezclarCanal9 u.b v.b k }

theorem negro_a_rgb10_es_cero :
    canalRGB9aRGB10 0 = 0 := by
  unfold canalRGB9aRGB10
  norm_num

theorem blanco_a_rgb10_es_255 :
    canalRGB9aRGB10 8 = 255 := by
  unfold canalRGB9aRGB10
  norm_num

theorem mezcla_canal_conmutativa (c1 c2 : __Q__) (k : Nat) :
    mezclarCanal9 c1 c2 k = mezclarCanal9 c2 c1 k := by
  unfold mezclarCanal9
  ring

theorem mezcla_mismo_canal_ciclo_cero (c : __Q__) :
    mezclarCanal9 c c 0 = c := by
  unfold mezclarCanal9
  simp
  ring

end CanonBase9.Colores
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Colores.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Colores.lean escrito")
