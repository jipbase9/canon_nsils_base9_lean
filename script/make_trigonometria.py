import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Trigonometria

def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36
def PI9_Q : __Q__ := 256 / 81
def PHI9_Q : __Q__ := 16 / 9
def RAD9_Q : __Q__ := 6561 / 64

def sin9Tabla (deg : Int) : __Q__ :=
  match deg % 324 with
  | 0 => 0
  | 36 => 4 / 9
  | 72 => 8 / 9
  | 108 => 4 / 9
  | 144 => 0
  | 180 => -8 / 9
  | 216 => -4 / 9
  | 252 => -4 / 9
  | 288 => 8 / 9
  | _ => 0

def cos9Tabla (deg : Int) : __Q__ :=
  match deg % 324 with
  | 0 => 8 / 9
  | 36 => 8 / 9
  | 72 => 4 / 9
  | 108 => -4 / 9
  | 144 => -8 / 9
  | 180 => -4 / 9
  | 216 => 4 / 9
  | 252 => -8 / 9
  | 288 => 4 / 9
  | _ => 8 / 9

def tan9Tabla (deg : Int) : __Q__ :=
  match deg % 324 with
  | 0 => 0
  | 36 => 1 / 2
  | 72 => 2
  | 108 => -1
  | 144 => 0
  | 180 => 2
  | 216 => -1
  | 252 => 1 / 2
  | 288 => 2
  | _ => 0

def sec9Valor (c : __Q__) : __Q__ :=
  1 / c

def csc9Valor (s : __Q__) : __Q__ :=
  1 / s

def moduloCuadradoTrig (s c : __Q__) : __Q__ :=
  s * s + c * c

theorem rad9_definicion_exacta :
    THETA9_Q / PI9_Q = RAD9_Q := by
  unfold THETA9_Q PI9_Q RAD9_Q
  norm_num

theorem sin9_36_grados :
    sin9Tabla 36 = 4 / 9 := by
  simp [sin9Tabla]

theorem cos9_36_grados :
    cos9Tabla 36 = 8 / 9 := by
  simp [cos9Tabla]

theorem identidad_pitagorica_36_grados :
    moduloCuadradoTrig (sin9Tabla 36) (cos9Tabla 36) = 80 / 81 := by
  unfold moduloCuadradoTrig
  simp [sin9Tabla, cos9Tabla]
  norm_num

theorem sin9_periodica_324 :
    sin9Tabla (36 + 324) = sin9Tabla 36 := by
  simp [sin9Tabla]

theorem cos9_periodica_324 :
    cos9Tabla (36 + 324) = cos9Tabla 36 := by
  simp [cos9Tabla]

end CanonBase9.Trigonometria
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Trigonometria.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Trigonometria.lean escrito")
