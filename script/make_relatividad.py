import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Relatividad

def C_9 : __Q__ := 9
def G_9 : __Q__ := 81 / 256
def HBAR_9 : __Q__ := 81 / 16
def ALPHA_9 : __Q__ := 8 / 121

def gammaCuadrado (v c : __Q__) : __Q__ :=
  1 / (1 - (v / c) ^ 2)

def energiaReposo (m0 c : __Q__) : __Q__ :=
  m0 * c ^ 2

def energiaReposoCuadrado (m0 c : __Q__) : __Q__ :=
  m0 ^ 2 * c ^ 4

def energiaMomentoCuadrado (p m0 c : __Q__) : __Q__ :=
  p ^ 2 * c ^ 2 + m0 ^ 2 * c ^ 4

def intervaloEspaciotiempoCuadrado (dx dt c : __Q__) : __Q__ :=
  c ^ 2 * dt ^ 2 - dx ^ 2

def radioSchwarzschild (M G c : __Q__) : __Q__ :=
  2 * G * M / c ^ 2

theorem energia_en_reposo_momento_cero (m0 c : __Q__) :
    energiaMomentoCuadrado 0 m0 c = energiaReposoCuadrado m0 c := by
  unfold energiaMomentoCuadrado energiaReposoCuadrado
  ring

theorem energia_reposo_al_cuadrado (m0 c : __Q__) :
    (energiaReposo m0 c) ^ 2 = energiaReposoCuadrado m0 c := by
  unfold energiaReposo energiaReposoCuadrado
  ring

theorem intervalo_nulo_en_luz (dx dt : __Q__) (h : dx = C_9 * dt) :
    intervaloEspaciotiempoCuadrado dx dt C_9 = 0 := by
  unfold intervaloEspaciotiempoCuadrado C_9
  rw [h]
  ring

theorem gamma_cuadrado_en_reposo (c : __Q__) (hc : c ≠ 0) :
    gammaCuadrado 0 c = 1 := by
  unfold gammaCuadrado
  field_simp [hc]

end CanonBase9.Relatividad
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Relatividad.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Relatividad.lean escrito")
