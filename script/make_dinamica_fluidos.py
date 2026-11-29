import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)
mul_sym = chr(0x00D7)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.DinamicaFluidos

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def CS9_Q : __Q__ := 342

def numeroReynolds (rho v L mu : __Q__) : __Q__ :=
  rho * v * L / mu

def numeroMach (v : __Q__) (c : __Q__ := CS9_Q) : __Q__ :=
  v / c

def caudal (Q A : __Q__) : __Q__ :=
  Q / A

def ecuacionContinuidad (A1 v1 A2 : __Q__) : __Q__ :=
  A1 * v1 / A2

def velocidadTerminal (r rhoP rhoF mu g : __Q__) : __Q__ :=
  2 * (r ^ 2) * (rhoP - rhoF) * g / (9 * mu)

def flujoPotencialUniforme (UInf x y : __Q__) : __Q__ __MUL__ __Q__ :=
  (UInf * x, UInf * y)

theorem mach_en_velocidad_sonido_canon :
    numeroMach CS9_Q CS9_Q = 1 := by
  unfold numeroMach CS9_Q
  norm_num

theorem continuidad_exacta_ejemplo :
    ecuacionContinuidad 4 3 6 = 2 := by
  unfold ecuacionContinuidad
  norm_num

theorem flujo_uniforme_ejemplo :
    flujoPotencialUniforme 2 3 5 = (6, 10) := by
  unfold flujoPotencialUniforme
  ext <;> norm_num

theorem reynolds_exacto_ejemplo :
    numeroReynolds 2 3 6 4 = 9 := by
  unfold numeroReynolds
  norm_num

end CanonBase9.DinamicaFluidos
""".replace("__Q__", q_sym).replace("__Z__", z_sym).replace("__MUL__", mul_sym)

pathlib.Path("CanonBase9/DinamicaFluidos.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/DinamicaFluidos.lean escrito")
