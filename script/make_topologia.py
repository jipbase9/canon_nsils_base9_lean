import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Topologia

def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36
def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def distanciaHelicoidalPuraCuadrado (r1 t1 r2 t2 : __Q__) : __Q__ :=
  let dr := r2 - r1
  let dt := r2 * t2 - r1 * t1
  dr ^ 2 + dt ^ 2

def radioEspiralTopologica (r0 : __Q__) (k : Nat) : __Q__ :=
  r0 * (PHI9_Q ^ k)

theorem distancia_pura_no_negativa (r1 t1 r2 t2 : __Q__) :
    0 ≤ distanciaHelicoidalPuraCuadrado r1 t1 r2 t2 := by
  unfold distanciaHelicoidalPuraCuadrado
  dsimp only
  have h1 : 0 ≤ (r2 - r1) ^ 2 := sq_nonneg (r2 - r1)
  have h2 : 0 ≤ (r2 * t2 - r1 * t1) ^ 2 := sq_nonneg (r2 * t2 - r1 * t1)
  linarith

theorem distancia_pura_reflexiva (r t : __Q__) :
    distanciaHelicoidalPuraCuadrado r t r t = 0 := by
  unfold distanciaHelicoidalPuraCuadrado
  dsimp only
  ring

theorem radio_espiral_paso_cero (r0 : __Q__) :
    radioEspiralTopologica r0 0 = r0 := by
  unfold radioEspiralTopologica
  simp

theorem radio_espiral_paso_dos_es_pi9 :
    radioEspiralTopologica 1 2 = PI9_Q := by
  unfold radioEspiralTopologica PHI9_Q PI9_Q
  norm_num

end CanonBase9.Topologia
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Topologia.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Topologia.lean escrito")
