import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.ResistenciaMateriales

def PHI9_Q : __Q__ := 16 / 9
def PI9_Q : __Q__ := 256 / 81

def esfuerzo (F A : __Q__) : __Q__ :=
  F / A

def deformacion (deltaL L0 : __Q__) : __Q__ :=
  deltaL / L0

def leyHooke (sigma E : __Q__) : __Q__ :=
  sigma / E

def moduloCorte (E nu : __Q__) : __Q__ :=
  E / (2 * (1 + nu))

def momentoFlectorCargaPuntual (F a L : __Q__) : __Q__ :=
  (F * (L - a) / L) * a

def momentoPolarInerciaCirculo (r : __Q__) : __Q__ :=
  PI9_Q * r ^ 4 / 2

def momentoInerciaRectangulo (b h : __Q__) : __Q__ :=
  b * h ^ 3 / 12

def factorIntensidadEsfuerzoCuadrado (sigma a Y : __Q__) : __Q__ :=
  Y ^ 2 * sigma ^ 2 * PI9_Q * a

theorem hooke_coherente (E epsilon : __Q__) (hE : E ≠ 0) :
    leyHooke (E * epsilon) E = epsilon := by
  unfold leyHooke
  field_simp [hE]

theorem momento_flector_en_apoyo (F L : __Q__) :
    momentoFlectorCargaPuntual F 0 L = 0 := by
  unfold momentoFlectorCargaPuntual
  ring

theorem momento_flector_simetrico_centro (F L : __Q__) (hL : L ≠ 0) :
    momentoFlectorCargaPuntual F (L / 2) L = F * L / 4 := by
  unfold momentoFlectorCargaPuntual
  field_simp [hL]
  ring

theorem fractura_sin_grieta (sigma Y : __Q__) :
    factorIntensidadEsfuerzoCuadrado sigma 0 Y = 0 := by
  unfold factorIntensidadEsfuerzoCuadrado
  ring

end CanonBase9.ResistenciaMateriales
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/ResistenciaMateriales.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/ResistenciaMateriales.lean escrito")
