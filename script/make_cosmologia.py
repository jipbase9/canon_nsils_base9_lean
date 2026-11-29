q_sym = "\u211a"
z_sym = "\u2124"

lean_code = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Cosmologia

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def H0_9 : __Q__ := 1 / 9
def G_9 : __Q__ := 81 / 256
def C_9 : __Q__ := 9
def T_CMB_9 : __Q__ := 9 / 4

def OMEGA_MATERIA : __Q__ := 1 / 4
def OMEGA_RADIACION : __Q__ := 0
def OMEGA_VACIO : __Q__ := 3 / 4
def OMEGA_TOTAL : __Q__ := 1
def N_ESPECTRAL : __Q__ := 1
def X_HIDROGENO : __Q__ := 3 / 4
def Y_HELIO : __Q__ := 1 / 4

def densidadCritica (H : __Q__ := H0_9) (G : __Q__ := G_9) : __Q__ :=
  3 * (H ^ 2) / (8 * PI9_Q * G)

def parametroDensidad (rho rho_c : __Q__) : __Q__ :=
  rho / rho_c

def ecuacionFriedmann (a rho : __Q__) (k : __Z__ := 0) (Lambda : __Q__ := 0)
    (G : __Q__ := G_9) (c : __Q__ := C_9) : __Q__ :=
  (8 * PI9_Q * G / 3) * rho - (k : __Q__) * (c ^ 2) / (a ^ 2) + Lambda * (c ^ 2) / 3

def factorEscalaVacio (exponente : __Z__ := 0) : __Q__ :=
  (9 : __Q__) ^ exponente

def factorEscalaRadiacionCuadrado (t : __Q__) (t0 : __Q__ := 1) : __Q__ :=
  t / t0

def edadUniverso (H0 : __Q__ := H0_9) : __Q__ :=
  1 / H0

def redshift (a : __Q__) : __Q__ :=
  1 / a - 1

def factorEscalaDesdeZ (z : __Q__) : __Q__ :=
  1 / (1 + z)

def velocidadRecesion (z : __Q__) (c : __Q__ := C_9) : __Q__ :=
  c * z

def temperaturaUniverso (a : __Q__) (T0 : __Q__ := T_CMB_9) : __Q__ :=
  T0 / a

def densidadEnergia9 (_H0 : __Q__ := H0_9)
    (Lambda : __Q__ := 3 * (H0_9 ^ 2) / (C_9 ^ 2)) : __Q__ :=
  Lambda * (C_9 ^ 2) / (8 * PI9_Q * G_9)

def escaladoDensidad (rho0 a : __Q__) (exponenteEntero : __Z__) : __Q__ :=
  rho0 * (a ^ exponenteEntero)

def funcionCorrelacion (r r0 : __Q__ := 1) (n : __Z__ := 2) : __Q__ :=
  (r / r0) ^ (-n)

def espectroPotencia (k : __Q__) (n : __Z__ := 1) : __Q__ :=
  k ^ n

def horizonteParticula (t : __Q__) (c : __Q__ := C_9) : __Q__ :=
  c * t

def horizonteEvento (H0 : __Q__ := H0_9) (c : __Q__ := C_9) : __Q__ :=
  c / H0

def distanciaComovil (z : __Q__) (H0 : __Q__ := H0_9) (c : __Q__ := C_9) : __Q__ :=
  (c / H0) * z

def tiempoConformacional (a : __Q__) (H0 : __Q__ := H0_9) : __Q__ :=
  -(1 : __Q__) / (H0 * a)

theorem suma_densidades_canonicas :
    OMEGA_MATERIA + OMEGA_RADIACION + OMEGA_VACIO = OMEGA_TOTAL := by
  unfold OMEGA_MATERIA OMEGA_RADIACION OMEGA_VACIO OMEGA_TOTAL
  norm_num

theorem suma_abundancias_primordiales :
    X_HIDROGENO + Y_HELIO = 1 := by
  unfold X_HIDROGENO Y_HELIO
  norm_num

theorem edad_universo_canonica :
    edadUniverso H0_9 = 9 := by
  unfold edadUniverso H0_9
  norm_num

theorem horizonte_evento_canonico :
    horizonteEvento H0_9 C_9 = 81 := by
  unfold horizonteEvento H0_9 C_9
  norm_num

theorem densidad_critica_canonica :
    densidadCritica H0_9 G_9 = 1 / 216 := by
  unfold densidadCritica H0_9 G_9 PI9_Q
  norm_num

theorem densidad_energia9_canonica :
    densidadEnergia9 H0_9 (3 * (H0_9 ^ 2) / (C_9 ^ 2)) = 1 / 216 := by
  unfold densidadEnergia9 H0_9 C_9 PI9_Q G_9
  norm_num

theorem factor_escala_vacio_cero :
    factorEscalaVacio 0 = 1 := by
  unfold factorEscalaVacio
  norm_num

theorem factor_escala_radiacion_cuadrado_uno :
    factorEscalaRadiacionCuadrado 1 1 = 1 := by
  unfold factorEscalaRadiacionCuadrado
  norm_num

theorem redshift_de_un_medio :
    redshift (1 / 2) = 1 := by
  unfold redshift
  norm_num

theorem factor_escala_desde_z_uno :
    factorEscalaDesdeZ 1 = 1 / 2 := by
  unfold factorEscalaDesdeZ
  norm_num

theorem velocidad_recesion_z_un_noveno :
    velocidadRecesion (1 / 9) C_9 = 1 := by
  unfold velocidadRecesion C_9
  norm_num

theorem temperatura_universo_en_uno :
    temperaturaUniverso 1 T_CMB_9 = 9 / 4 := by
  unfold temperaturaUniverso T_CMB_9
  norm_num

theorem horizonte_particula_en_uno :
    horizonteParticula 1 C_9 = 9 := by
  unfold horizonteParticula C_9
  norm_num

theorem distancia_comovil_z_uno :
    distanciaComovil 1 H0_9 C_9 = 81 := by
  unfold distanciaComovil H0_9 C_9
  norm_num

theorem tiempo_conformacional_en_uno :
    tiempoConformacional 1 H0_9 = -9 := by
  unfold tiempoConformacional H0_9
  norm_num

end CanonBase9.Cosmologia
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

with open("CanonBase9/Cosmologia.lean", "w", encoding="utf-8") as f:
    f.write(lean_code)
print("OK: CanonBase9/Cosmologia.lean escrito")
