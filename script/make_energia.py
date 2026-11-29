import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Energia

def C_9 : __Q__ := 9
def G_9 : __Q__ := 81 / 10
def FACTOR_EMISION_9 : __Q__ := 5 / 10
def EFICIENCIA_SOLAR_9 : __Q__ := 2 / 10
def CP_9 : __Q__ := 4 / 10
def EFICIENCIA_HIDRO_9 : __Q__ := 9 / 10
def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def potenciaSolar (irradiancia area : __Q__) (eficiencia : __Q__ := EFICIENCIA_SOLAR_9) : __Q__ :=
  irradiancia * area * eficiencia

def irradianciaCuadrado (I0 : __Q__) (k : __Z__) : __Q__ :=
  (I0 ^ 2) * (PHI9_Q ^ (2 * k))

def limiteBetz : __Q__ :=
  16 / 27

def velocidadOptima (vEntrada : __Q__) : __Q__ :=
  (2 / 3 : __Q__) * vEntrada

def potenciaEolica (rho A v : __Q__) (Cp : __Q__ := CP_9) : __Q__ :=
  (1 / 2 : __Q__) * rho * A * (v ^ 3) * Cp

def energiaNuclear (masa : __Q__) (c : __Q__ := C_9) : __Q__ :=
  masa * (c ^ 2)

def ahorroEnergetico (eAntes eDespues : __Q__) : __Q__ :=
  (eAntes - eDespues) / eAntes

theorem energia_fision_masa_uno :
    energiaNuclear 1 C_9 = 81 := by
  unfold energiaNuclear C_9
  norm_num

theorem ahorro_energetico_mitad :
    ahorroEnergetico 10 5 = 1 / 2 := by
  unfold ahorroEnergetico
  norm_num

theorem velocidad_optima_lineal (v : __Q__) :
    velocidadOptima (3 * v) = 2 * v := by
  unfold velocidadOptima
  ring

theorem irradiancia_cuadrado_k_cero (I0 : __Q__) :
    irradianciaCuadrado I0 0 = I0 ^ 2 := by
  unfold irradianciaCuadrado
  simp

end CanonBase9.Energia
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Energia.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Energia.lean escrito")
