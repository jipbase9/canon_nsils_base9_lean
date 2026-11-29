import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Criptografia

def MODULO_9 : __Z__ := 9
def RAIZ_MAX_9 : __Z__ := 8
def E_PUBLICO_9 : __Z__ := 3
def P9_MODULO : __Z__ := 19683

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def desplazamientoAngular (angulo : __Z__) : __Z__ :=
  (angulo / 36) % MODULO_9

def cifrarCesarIdx (idx desplazamiento : __Z__) : __Z__ :=
  (idx + desplazamiento) % MODULO_9

def descifrarCesarIdx (idx desplazamiento : __Z__) : __Z__ :=
  (idx - desplazamiento) % MODULO_9

def cifrarDh9 (g a p : __Z__) : __Z__ :=
  (g ^ a.toNat) % p

def compartirDh9 (otroA b p : __Z__) : __Z__ :=
  (otroA ^ b.toNat) % p

def raizDigital9 (n : __Z__) : __Z__ :=
  n % RAIZ_MAX_9

def hashPhi9Escala (sumaOrd : __Q__) : __Q__ :=
  (sumaOrd * PHI9_Q) * 9

theorem p9_es_tres_a_la_nueve :
    P9_MODULO = (3 : __Z__) ^ 9 := by
  unfold P9_MODULO
  norm_num

theorem angulo_288_da_8_pasos :
    desplazamientoAngular 288 = 8 := by
  unfold desplazamientoAngular MODULO_9
  norm_num

theorem cesar_ida_y_vuelta_idx :
    descifrarCesarIdx (cifrarCesarIdx 4 7) 7 = 4 := by
  unfold descifrarCesarIdx cifrarCesarIdx MODULO_9
  norm_num

theorem dh9_claves_coinciden_ejemplo :
    compartirDh9 (cifrarDh9 9 3 19683) 5 19683 =
      compartirDh9 (cifrarDh9 9 5 19683) 3 19683 := by
  unfold compartirDh9 cifrarDh9
  norm_num

theorem raiz_digital_9_de_nueve :
    raizDigital9 9 = 1 := by
  unfold raizDigital9 RAIZ_MAX_9
  norm_num

theorem hash_phi9_escala_unitaria :
    hashPhi9Escala 1 = 16 := by
  unfold hashPhi9Escala PHI9_Q
  norm_num

end CanonBase9.Criptografia
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Criptografia.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Criptografia.lean escrito")
