import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TeoriaRepresentaciones

def PI9_Q : __Q__ := 256 / 81

def dimensionSU2 (j : __Q__) : __Q__ :=
  2 * j + 1

def trazaDiagonal2 (a d : __Q__) : __Q__ :=
  a + d

def escalarDiagonal2 (c a d : __Q__) : __Q__ :=
  c * a + c * d

theorem dimension_su2_espin_cero :
    dimensionSU2 0 = 1 := by
  unfold dimensionSU2
  norm_num

theorem dimension_su2_espin_medio :
    dimensionSU2 (1 / 2) = 2 := by
  unfold dimensionSU2
  norm_num

theorem traza_diagonal_conmutativa (a d : __Q__) :
    trazaDiagonal2 a d = trazaDiagonal2 d a := by
  unfold trazaDiagonal2
  ring

theorem escalar_traza_factorizable (c a d : __Q__) :
    escalarDiagonal2 c a d = c * trazaDiagonal2 a d := by
  unfold escalarDiagonal2 trazaDiagonal2
  ring

end CanonBase9.TeoriaRepresentaciones
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TeoriaRepresentaciones.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TeoriaRepresentaciones.lean escrito")
