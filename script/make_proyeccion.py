import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Proyeccion

def PHI9_Q : __Q__ := 16 / 9
def Z_BACKUP_Q : __Q__ := 1 / 100

def zEfectiva (z : __Q__) : __Q__ :=
  if z = 0 then Z_BACKUP_Q else z

def proyectarPantalla (x y z aspect : __Q__) : __Q__ × __Q__ :=
  let ze := zEfectiva z
  ((x / ze) * aspect, y / ze)

def proyectarCanon (x y z : __Q__) : __Q__ × __Q__ :=
  proyectarPantalla x y z PHI9_Q

theorem z_efectiva_no_cero_en_cero :
    zEfectiva 0 = 1 / 100 := by
  unfold zEfectiva Z_BACKUP_Q
  simp

theorem proyectar_origen_en_cero (z aspect : __Q__) :
    proyectarPantalla 0 0 z aspect = (0, 0) := by
  unfold proyectarPantalla
  simp

theorem proyectar_canon_usa_phi9 (x y z : __Q__) :
    proyectarCanon x y z = proyectarPantalla x y z PHI9_Q := by
  rfl

theorem relacion_aspecto_x (x y z aspect : __Q__) (hze : zEfectiva z ≠ 0) :
    (proyectarPantalla x y z aspect).1 * zEfectiva z = x * aspect := by
  unfold proyectarPantalla
  dsimp
  field_simp [hze]

end CanonBase9.Proyeccion
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Proyeccion.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Proyeccion.lean escrito")
