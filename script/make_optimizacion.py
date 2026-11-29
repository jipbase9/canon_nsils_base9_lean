import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Optimizacion

def LR_9 : __Q__ := 1 / 10
def MAX_ITER_9 : Nat := 100
def TOL_9 : __Q__ := 1 / (10 ^ 8)
def MOMENTUM_9 : __Q__ := 9 / 10
def T9_Q : __Q__ := 1 / 3
def PHI9_Q : __Q__ := 16 / 9

def pasoGradienteEscalar (x lr g factor : __Q__) : __Q__ :=
  x - lr * g * factor

def pasoMomentumVelocidad (v momentum lr g factor : __Q__) : __Q__ :=
  momentum * v + lr * g * factor

def puntoMedioTernario (a b : __Q__) : __Q__ :=
  (a + b) / 2

def primerTercio (a b : __Q__) : __Q__ :=
  a + (b - a) * T9_Q

def segundoTercio (a b : __Q__) : __Q__ :=
  b - (b - a) * T9_Q

theorem paso_gradiente_gradiente_cero (x lr factor : __Q__) :
    pasoGradienteEscalar x lr 0 factor = x := by
  unfold pasoGradienteEscalar
  ring

theorem punto_medio_en_extremos (a : __Q__) :
    puntoMedioTernario a a = a := by
  unfold puntoMedioTernario
  ring

theorem tercios_simetricos (a b : __Q__) :
    primerTercio a b + segundoTercio a b = a + b := by
  unfold primerTercio segundoTercio T9_Q
  ring

theorem momentum_complemento_uno :
    MOMENTUM_9 + (1 / 10 : __Q__) = 1 := by
  unfold MOMENTUM_9
  norm_num

end CanonBase9.Optimizacion
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Optimizacion.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Optimizacion.lean escrito")
