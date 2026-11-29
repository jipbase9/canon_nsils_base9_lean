Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Automatizacion

def PHI9_Q : {Q} := 16 / 9
def PI9_Q : {Q} := 256 / 81
def THETA9_AU : {Q} := 324
def CERO_9 : {Q} := 1
def CS9_Q : {Q} := 342
def F0_Q : {Q} := 81 / 2
def U9_Q : {Q} := 36

def NIVELES_SCADA_9 : {Z} := 9
def ZONAS_HMI_9 : {Z} := 9
def GDL_MAX_9 : {Z} := 9
def ESTACIONES_9 : {Z} := 9

def resolucionEncoder (nBits : Nat) : {Q} :=
  THETA9_AU / ((9 : {Q}) ^ nBits)

def resolucionPotenciometro (L : {Q}) (nBits : Nat) : {Q} :=
  L / ((9 : {Q}) ^ nBits)

def acondicionamientoFiltroRC (R C : {Q}) : {Q} :=
  1 / (2 * PI9_Q * R * C)

def gananciaAmplificadorInstrumentacion (R_gain R2 R3 R1 : {Q}) : {Q} :=
  (1 + 2 * R_gain / R1) * (R3 / R2)

def zieglerNichols (Ku Tu : {Q}) : {Q} \u00d7 {Q} \u00d7 {Q} :=
  let Kp := (3 / 5 : {Q}) * Ku
  let Ki := 2 * Kp / Tu
  let Kd := Kp * Tu / 8
  (Kp, Ki, Kd)

def latenciaRed (d : {Q}) (c : {Q} := CS9_Q) : {Q} :=
  d / c

def throughputEthernet (payload overhead : {Q} := 9) : {Q} :=
  payload / (payload + overhead)

def throughputCelula (T_ciclo : {Q}) : {Q} :=
  9 / T_ciclo

theorem encoder_cero_bits :
    resolucionEncoder 0 = 324 := by
  unfold resolucionEncoder THETA9_AU
  norm_num

theorem encoder_un_bit :
    resolucionEncoder 1 = 36 := by
  unfold resolucionEncoder THETA9_AU
  norm_num

theorem latencia_en_cs9 (d : {Q}) :
    latenciaRed d CS9_Q = d / 342 := by
  unfold latenciaRed CS9_Q
  rfl

theorem throughput_celula_nueve :
    throughputCelula 9 = 1 := by
  unfold throughputCelula
  norm_num

theorem ziegler_nichols_kp (Ku Tu : {Q}) :
    (zieglerNichols Ku Tu).1 = (3 / 5 : {Q}) * Ku := by
  unfold zieglerNichols
  rfl

end CanonBase9.Automatizacion
"""

with open("CanonBase9/Automatizacion.lean", "w", encoding="utf-8") as f:
    f.write(code)