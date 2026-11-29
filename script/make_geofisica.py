import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Geofisica

def R_T_9 : __Q__ := 729
def M_T_9 : __Q__ := 531441
def G_9 : __Q__ := 81 / 256
def G_T_9 : __Q__ := 9
def RHO_T_9 : __Q__ := 9
def OMEGA_T_9 : __Q__ := 1 / 9
def C_S9_GEO : __Q__ := 342
def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def velocidadOndaSCuadrado : __Q__ :=
  (C_S9_GEO ^ 2) / 3

def tiempoViaje (distancia : __Q__) (velocidad : __Q__ := C_S9_GEO) : __Q__ :=
  distancia / velocidad

def declinacionMagneticaCuadrado (Bx By : __Q__) : __Q__ :=
  (By / Bx) ^ 2

def flujoGeotermico (K : __Q__) (dT_dz : __Q__ := 1 / 9) : __Q__ :=
  -K * dT_dz

def numeroRayleigh (alpha rho g dT d kappa eta : __Q__) : __Q__ :=
  alpha * rho * g * dT * (d ^ 3) / (kappa * eta)

def distanciaGeodesicaCuadrado (dr r dtheta : __Q__) : __Q__ :=
  (dr ^ 2) + (r ^ 2) * (dtheta ^ 2)

def derivaContinental (k : __Z__) (v0 : __Q__ := G_T_9) : __Q__ :=
  v0 * (PHI9_Q ^ k)

def radioPlano9 (k : __Z__) : __Q__ :=
  R_T_9 * (PHI9_Q ^ k)

theorem vp_vs_cuadrado_es_tres (h : C_S9_GEO ^ 2 ≠ 0) :
    (C_S9_GEO ^ 2) / velocidadOndaSCuadrado = 3 := by
  unfold velocidadOndaSCuadrado
  field_simp [h]

theorem viaje_en_un_segundo_canon :
    tiempoViaje C_S9_GEO C_S9_GEO = 1 := by
  unfold tiempoViaje
  norm_num

theorem deriva_k_cero (v0 : __Q__) :
    derivaContinental (0 : __Z__) v0 = v0 := by
  unfold derivaContinental
  simp

theorem radio_plano_k_cero :
    radioPlano9 (0 : __Z__) = R_T_9 := by
  unfold radioPlano9
  simp

end CanonBase9.Geofisica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Geofisica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Geofisica.lean escrito")
