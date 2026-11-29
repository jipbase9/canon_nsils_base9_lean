import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.MecanicaCuantica

def HBAR_9 : __Q__ := 81 / 16
def ALPHA_9 : __Q__ := 8 / 121
def E9_Q : __Q__ := 9
def T9_Q : __Q__ := 1 / 3
def PHI9_Q : __Q__ := 16 / 9
def NORMALIZACION_9 : __Q__ := T9_Q

def nivelEnergiaHidrogeno (n : __Q__) : __Q__ :=
  -(1377 / (320 * (n ^ 2)))

def transicionEnergia (ni nf : __Q__) : __Q__ :=
  nivelEnergiaHidrogeno ni - nivelEnergiaHidrogeno nf

def frecuenciaTransicion (ni nf : __Q__) : __Q__ :=
  transicionEnergia ni nf / HBAR_9

def fidelidadEscalar (a b : __Q__) : __Q__ :=
  (a * b) ^ 2

def densidadProbabilidad (psi : __Q__) : __Q__ :=
  psi ^ 2

theorem normalizacion_es_t9 :
    NORMALIZACION_9 = 1 / 3 := by
  unfold NORMALIZACION_9 T9_Q
  norm_num

theorem nivel_base_hidrogeno :
    nivelEnergiaHidrogeno 1 = -(1377 / 320) := by
  unfold nivelEnergiaHidrogeno
  norm_num

theorem transicion_mismo_nivel (n : __Q__) :
    transicionEnergia n n = 0 := by
  unfold transicionEnergia
  ring

theorem fidelidad_simetrica (a b : __Q__) :
    fidelidadEscalar a b = fidelidadEscalar b a := by
  unfold fidelidadEscalar
  ring

end CanonBase9.MecanicaCuantica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/MecanicaCuantica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/MecanicaCuantica.lean escrito")
