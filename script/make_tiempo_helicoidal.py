import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TiempoHelicoidal

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81
def THETA9_Q : __Q__ := 324
def U9_Q : __Q__ := 36
def E9_Q : __Q__ := 9
def T9_Q : __Q__ := 1 / 3
def N09_Q : __Q__ := 9 / 10
def F0_Q : __Q__ := 81 / 2
def T_UC_Q : __Q__ := 54

def tiempoBase9 (t10 : __Q__) : __Q__ :=
  t10 * N09_Q

def tiempoBase10 (t9 : __Q__) : __Q__ :=
  t9 / N09_Q

def periodoDesdeFrecuencia (f9 : __Q__) : __Q__ :=
  1 / f9

def tiempoCanonico (t9 : __Q__) : __Q__ :=
  t9 / T_UC_Q

def tiempoDesdeCanonico (tCan : __Q__) : __Q__ :=
  tCan * T_UC_Q

def periodoMAS (omega9 : __Q__) : __Q__ :=
  2 * PI9_Q / omega9

def periodoPenduloCuadrado (l9 g9 : __Q__) : __Q__ :=
  4 * PI9_Q * PI9_Q * l9 / g9

def vidaMedia (lambda9 : __Q__) : __Q__ :=
  1 / lambda9

theorem conversion_tiempo_ida_vuelta (t10 : __Q__) :
    tiempoBase10 (tiempoBase9 t10) = t10 := by
  unfold tiempoBase10 tiempoBase9 N09_Q
  norm_num

theorem conversion_canonico_ida_vuelta (tCan : __Q__) :
    tiempoCanonico (tiempoDesdeCanonico tCan) = tCan := by
  unfold tiempoCanonico tiempoDesdeCanonico T_UC_Q
  norm_num

theorem vida_media_inversa_frecuencia (f9 : __Q__) (hf : f9 ≠ 0) :
    vidaMedia (periodoDesdeFrecuencia f9) = f9 := by
  unfold vidaMedia periodoDesdeFrecuencia
  field_simp [hf]

theorem octava_tres_frecuencia_base9 :
    F0_Q * (2 ^ 3) = 324 := by
  unfold F0_Q
  norm_num

end CanonBase9.TiempoHelicoidal
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TiempoHelicoidal.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TiempoHelicoidal.lean escrito")
