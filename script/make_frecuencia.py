import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Frecuencia

def F0_Q : __Q__ := 81 / 2
def F_CLOCK_9 : __Q__ := 54
def FS_9 : __Q__ := 486
def N_OCTAVAS : Nat := 6
def N_NOTAS : Nat := 12

def secuenciaA : Nat -> __Q__
  | 0 => 0
  | 1 => 4
  | 2 => 9
  | 3 => 14
  | 4 => 19
  | 5 => 24
  | 6 => 30
  | 7 => 36
  | 8 => 42
  | 9 => 49
  | 10 => 56
  | 11 => 64
  | _ => 0

def frecuenciaCanonica (n m : Nat) : __Q__ :=
  9 * (72 + secuenciaA n) * ((2 : __Q__) ^ m) / 16

def frecuenciaMi (m : Nat) : __Q__ :=
  frecuenciaCanonica 0 m

def frecuenciaDesplazada (n m : Nat) (k : __Z__) : __Q__ :=
  frecuenciaCanonica n m * ((2 : __Q__) ^ k)

theorem f0_nota_mi_octava_cero :
    frecuenciaCanonica 0 0 = F0_Q := by
  unfold frecuenciaCanonica secuenciaA F0_Q
  norm_num

theorem muestreo_es_nueve_por_reloj :
    FS_9 = 9 * F_CLOCK_9 := by
  unfold FS_9 F_CLOCK_9
  norm_num

theorem matriz_total_72_valores :
    N_OCTAVAS * N_NOTAS = 72 := by
  unfold N_OCTAVAS N_NOTAS
  norm_num

theorem mi_octava_uno_es_81 :
    frecuenciaMi 1 = 81 := by
  unfold frecuenciaMi frecuenciaCanonica secuenciaA
  norm_num

theorem desplazamiento_cero_identidad (n m : Nat) :
    frecuenciaDesplazada n m (0 : __Z__) = frecuenciaCanonica n m := by
  unfold frecuenciaDesplazada
  simp

end CanonBase9.Frecuencia
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Frecuencia.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Frecuencia.lean escrito")
