import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Audio

def F_REFRESH_9_Q : __Q__ := 54
def BUFFER_9_Q : __Q__ := 486
def FS_CANON_9_Q : __Q__ := 46656
def F0_Q : __Q__ := 81 / 2
def F_MIN_9_Q : __Q__ := 81 / 4
def F_MAX_9_Q : __Q__ := 20736
def CS9_Q : __Q__ := 342
def D_OIDOS_9_Q : __Q__ := 9

def BITS_9 : __Z__ := 18
def CANALES_9 : __Z__ := 9

def aN (n : Nat) : __Q__ :=
  match n with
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

def frecuenciaExacta (n m : Nat) : __Q__ :=
  9 * (72 + aN n) * (2 ^ m) / 16

def itdHelicoidal (sinTheta : __Q__) : __Q__ :=
  D_OIDOS_9_Q * sinTheta / CS9_Q

theorem buffer9_es_nueve_veces_refresh :
    BUFFER_9_Q = 9 * F_REFRESH_9_Q := by
  unfold BUFFER_9_Q F_REFRESH_9_Q
  norm_num

theorem fs_canon9_factorizacion :
    FS_CANON_9_Q = (9 ^ 3) * (2 ^ 6) := by
  unfold FS_CANON_9_Q
  norm_num

theorem rango_espiral_audio_exacto :
    F_MIN_9_Q = F0_Q / 2 ∧ F_MAX_9_Q = F0_Q * 512 := by
  unfold F_MIN_9_Q F_MAX_9_Q F0_Q
  norm_num

theorem frecuencia_base_n0_m0 :
    frecuenciaExacta 0 0 = 81 / 2 := by
  unfold frecuenciaExacta aN
  norm_num

theorem itd_en_cero (sinTheta : __Q__) (h : sinTheta = 0) :
    itdHelicoidal sinTheta = 0 := by
  unfold itdHelicoidal D_OIDOS_9_Q CS9_Q
  rw [h]
  norm_num

end CanonBase9.Audio
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Audio.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Audio.lean escrito")
