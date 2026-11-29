Q = "\u211a"
Z = "\u2124"
NEQ = "\u2260"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Fisica

def PHI9_Q : {Q} := 16 / 9
def PI9_Q : {Q} := 256 / 81
def THETA9_Q : {Q} := 324
def F0_Q : {Q} := 81 / 2
def CS9_Q : {Q} := 342
def C9_Q : {Q} := 9
def H9_PLANCK : {Q} := 81 / 16
def G9 : {Q} := 81 / 256
def ALPHA9 : {Q} := 8 / 121
def K_B9 : {Q} := 81 / 16
def Z_AIRE_9 : {Q} := CS9_Q

def longitudOndaHelicoidal (f : {Q}) : {Q} := CS9_Q / f
def periodoHelicoidal (f : {Q}) : {Q} := 1 / f
def frecuenciaAngular (f : {Q}) : {Q} := THETA9_Q * f
def numeroOnda (f : {Q}) : {Q} := THETA9_Q / longitudOndaHelicoidal f
def impedanciaAcustica (densidad : {Q}) : {Q} := densidad * CS9_Q
def intensidadAcustica (presion densidad : {Q}) : {Q} :=
  (presion * presion) / (2 * densidad * CS9_Q)
def potenciaAcustica (intensidad area : {Q}) : {Q} := intensidad * area
def nivelIntensidad (I I0 : {Q}) : {Q} := F0_Q * (I / I0)
def nivelPresion (p p0 : {Q}) : {Q} := F0_Q * (p / p0)

def factorRadialEntero (k : {Z}) : {Q} := PHI9_Q ^ k

def dopplerBinaural (f_src v_obs v_src : {Q}) (k : {Z}) : {Q} :=
  f_src * ((CS9_Q + v_obs) / (CS9_Q + v_src)) * factorRadialEntero k

def energiaCinetica (masa velocidad : {Q}) (k : {Z}) : {Q} :=
  (1 / 2 : {Q}) * masa * (velocidad * velocidad) * factorRadialEntero k

def energiaPotencial (masa g altura : {Q}) : {Q} := masa * g * altura

def energiaTotal (masa velocidad g altura : {Q}) (k : {Z}) : {Q} :=
  energiaCinetica masa velocidad k + energiaPotencial masa g altura

def fuerzaNewtonHelicoidal (masa aceleracion : {Q}) : {Q} := masa * aceleracion
def momentumLineal (masa velocidad : {Q}) : {Q} := masa * velocidad
def energiaReposo (masa : {Q}) : {Q} := masa * (C9_Q * C9_Q)

theorem coherencia_velocidad_onda (f : {Q}) (hf : f {NEQ} 0) :
    frecuenciaAngular f / numeroOnda f = CS9_Q := by
  unfold frecuenciaAngular numeroOnda longitudOndaHelicoidal THETA9_Q CS9_Q
  field_simp [hf]

theorem lambda_por_frecuencia (f : {Q}) (hf : f {NEQ} 0) :
    longitudOndaHelicoidal f * f = CS9_Q := by
  unfold longitudOndaHelicoidal
  field_simp [hf]

theorem frecuencia_angular_no_2pi :
    frecuenciaAngular 1 {NEQ} 2 * PI9_Q := by
  unfold frecuenciaAngular THETA9_Q PI9_Q
  norm_num

theorem nivel_intensidad_lineal (I1 I2 I0 : {Q}) :
    nivelIntensidad (I1 + I2) I0 = nivelIntensidad I1 I0 + nivelIntensidad I2 I0 := by
  unfold nivelIntensidad
  ring

theorem doppler_estacionario (f_src : {Q}) (k : {Z}) :
    dopplerBinaural f_src 0 0 k = f_src * factorRadialEntero k := by
  unfold dopplerBinaural CS9_Q
  simp

theorem energia_reposo_exacta (m : {Q}) :
    energiaReposo m = 81 * m := by
  unfold energiaReposo C9_Q
  ring

theorem energia_cinetica_k0 (m v : {Q}) :
    energiaCinetica m v 0 = (1 / 2 : {Q}) * m * (v * v) := by
  unfold energiaCinetica factorRadialEntero
  simp

end CanonBase9.Fisica
"""

with open("CanonBase9/Fisica.lean", "w", encoding="utf-8") as f:
    f.write(code)