import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Quimica

def R_9 : __Q__ := 81 / 16
def K_B_9 : __Q__ := 81 / 16
def N_A_9 : __Q__ := 81
def E_9_Q : __Q__ := 9
def E_ION_H_9 : __Q__ := (68 / 5) * (81 / 256)
def PH_NEUTRO_9 : __Q__ := 9 / 2
def U9_Q : __Q__ := 36
def THETA9_Q : __Q__ := 324
def PHI9_Q : __Q__ := 16 / 9
def T9_Q : __Q__ := 1 / 3

def energiaNivelAtomico (n Z : __Q__) : __Q__ :=
  -(68 / 5) * ((Z ^ 2) / (n ^ 2)) * (81 / 256)

def energiaEnlaceCovalenteCuadrado (eA eB : __Q__) : __Q__ :=
  eA * eB

def longitudEnlace (r0 : __Q__) (k : Nat) : __Q__ :=
  r0 * (PHI9_Q ^ k)

def anguloEnlaceHelicoidal (nPares : __Q__) : __Q__ :=
  THETA9_Q / nPares

def energiaLibreGibbs (H T S : __Q__) : __Q__ :=
  H - T * S

def phDesdePoh (pOH : __Q__) : __Q__ :=
  9 - pOH

def vidaMediaPrimerOrden (k : __Q__) : __Q__ :=
  T9_Q / k

def vidaMediaSegundoOrden (k A0 : __Q__) : __Q__ :=
  1 / (k * A0)

theorem ionizacion_hidrogeno_valor :
    E_ION_H_9 = 1377 / 320 := by
  unfold E_ION_H_9
  norm_num

theorem enlace_covalente_conmutativo (eA eB : __Q__) :
    energiaEnlaceCovalenteCuadrado eA eB = energiaEnlaceCovalenteCuadrado eB eA := by
  unfold energiaEnlaceCovalenteCuadrado
  ring

theorem gibbs_en_equilibrio (H T S : __Q__) (h : H = T * S) :
    energiaLibreGibbs H T S = 0 := by
  unfold energiaLibreGibbs
  linarith

theorem ph_poh_suma_nueve (pOH : __Q__) :
    phDesdePoh pOH + pOH = 9 := by
  unfold phDesdePoh
  ring

theorem angulo_tetraedrico_es_81 :
    anguloEnlaceHelicoidal 4 = 81 := by
  unfold anguloEnlaceHelicoidal THETA9_Q
  norm_num

end CanonBase9.Quimica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Quimica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Quimica.lean escrito")
