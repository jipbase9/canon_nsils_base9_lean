import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.OsciladorHelicoidal

def PERIODO_ANGULAR_9 : __Q__ := 324
def PASO_ANGULAR_9 : __Q__ := 36
def N_PASOS_POR_CICLO : Nat := 9
def OMEGA_9 : __Q__ := 2
def PHI9_Q : __Q__ := 16 / 9

def energiaRadialEscalar (r : __Q__) : __Q__ :=
  r ^ 2

def energiaCineticaEscalar (v : __Q__) : __Q__ :=
  (1 / 2) * (v ^ 2)

def energiaTotalEscalar (r v : __Q__) : __Q__ :=
  energiaCineticaEscalar v + energiaRadialEscalar r

def momentoAngularEscalar (r : __Q__) : __Q__ :=
  (r ^ 2) * PASO_ANGULAR_9

def frecuenciaHelicoidal : __Q__ :=
  1 / PERIODO_ANGULAR_9

theorem ciclos_por_periodo :
    N_PASOS_POR_CICLO * PASO_ANGULAR_9 = PERIODO_ANGULAR_9 := by
  unfold N_PASOS_POR_CICLO PASO_ANGULAR_9 PERIODO_ANGULAR_9
  norm_num

theorem energia_total_en_reposo (r : __Q__) :
    energiaTotalEscalar r 0 = r ^ 2 := by
  unfold energiaTotalEscalar energiaCineticaEscalar energiaRadialEscalar
  ring

theorem momento_angular_en_cero :
    momentoAngularEscalar 0 = 0 := by
  unfold momentoAngularEscalar
  ring

theorem frecuencia_por_periodo :
    frecuenciaHelicoidal * PERIODO_ANGULAR_9 = 1 := by
  unfold frecuenciaHelicoidal PERIODO_ANGULAR_9
  norm_num

end CanonBase9.OsciladorHelicoidal
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/OsciladorHelicoidal.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/OsciladorHelicoidal.lean escrito")
