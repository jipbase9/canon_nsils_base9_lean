import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.MachineLearning

def LR_9_ML : __Q__ := 1 / 100
def N_ITER_9 : Nat := 1000
def SEMILLA_9 : Nat := 42
def E9_ML : __Q__ := 9
def PHI9_Q : __Q__ := 16 / 9

def predecirLinealEscalar (x w b : __Q__) : __Q__ :=
  x * w + b

def pasoGradienteEscalar (w lr grad : __Q__) : __Q__ :=
  w - lr * grad

def factorHelicoidalEntero (k : __Z__) : __Q__ :=
  PHI9_Q ^ k

def f1Exacto (precisionVal recallVal : __Q__) : __Q__ :=
  2 * precisionVal * recallVal / (precisionVal + recallVal)

theorem prediccion_en_cero (w b : __Q__) :
    predecirLinealEscalar 0 w b = b := by
  unfold predecirLinealEscalar
  ring

theorem factor_helicoidal_k_cero :
    factorHelicoidalEntero (0 : __Z__) = 1 := by
  unfold factorHelicoidalEntero
  simp

theorem paso_gradiente_nulo (w lr : __Q__) :
    pasoGradienteEscalar w lr 0 = w := by
  unfold pasoGradienteEscalar
  ring

theorem f1_identico (p : __Q__) (hp : p ≠ 0) :
    f1Exacto p p = p := by
  unfold f1Exacto
  have h2p : p + p ≠ 0 := by linarith
  field_simp [hp, h2p]
  ring

end CanonBase9.MachineLearning
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MachineLearning.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MachineLearning.lean escrito")
