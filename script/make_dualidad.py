import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Dualidad

def PHI9_Q : __Q__ := 16 / 9
def THETA9_Z : __Z__ := 324
def PASO_ANGULAR_Z : __Z__ := 36

def pasosRetícula (angulo : __Z__) : __Z__ :=
  angulo / PASO_ANGULAR_Z

def radioPlanoExacto (r0 : __Q__) (pasos36 : __Z__) : __Q__ :=
  r0 * (PHI9_Q ^ pasos36)

def radioEsfericoExacto (r0 : __Q__) (pasos36 pasos324 : __Z__) : __Q__ :=
  r0 * (PHI9_Q ^ pasos36) * (PHI9_Q ^ pasos324)

theorem invariancia_azimut_cero (r0 : __Q__) (pasos36 : __Z__) :
    radioEsfericoExacto r0 pasos36 0 = radioPlanoExacto r0 pasos36 := by
  unfold radioEsfericoExacto radioPlanoExacto
  simp

theorem circulo_pleno_son_nueve_pasos :
    pasosRetícula THETA9_Z = 9 := by
  unfold pasosRetícula THETA9_Z PASO_ANGULAR_Z
  norm_num

theorem radio_plano_un_paso_canon :
    radioPlanoExacto 1 1 = 16 / 9 := by
  unfold radioPlanoExacto PHI9_Q
  norm_num

end CanonBase9.Dualidad
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Dualidad.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Dualidad.lean escrito")
