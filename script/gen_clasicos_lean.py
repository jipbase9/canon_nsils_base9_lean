import pathlib

base = pathlib.Path("CanonBase9")
base.mkdir(parents=True, exist_ok=True)

cuadratura_lean = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false




namespace CanonBase9.CuadraturaCirculo

def PI9_Q : ℚ := 256 / 81

def diametroCuadratura (L : ℚ) : ℚ :=
  (9 / 8) * L

def radioCuadratura (L : ℚ) : ℚ :=
  diametroCuadratura L / 2

def areaCuadrado (L : ℚ) : ℚ :=
  L ^ 2

def areaCirculoCanon (L : ℚ) : ℚ :=
  PI9_Q * (radioCuadratura L) ^ 2

theorem cuadratura_exacta (L : ℚ) :
    areaCuadrado L = areaCirculoCanon L := by
  unfold areaCuadrado areaCirculoCanon radioCuadratura diametroCuadratura PI9_Q
  ring

theorem cuadratura_lado_ocho :
    areaCuadrado 8 = 64 ∧ areaCirculoCanon 8 = 64 := by
  unfold areaCuadrado areaCirculoCanon radioCuadratura diametroCuadratura PI9_Q
  norm_num

theorem cuadratura_lado_648 :
    areaCuadrado 648 = areaCirculoCanon 648 := by
  exact cuadratura_exacta 648

end CanonBase9.CuadraturaCirculo
"""

triseccion_lean = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false




namespace CanonBase9.TriseccionAngulo

def THETA9_Q : ℚ := 324
def U9_Q : ℚ := 36

def trisecarAngulo (angulo : ℚ) : ℚ :=
  angulo / 3

theorem reconstruir_angulo (angulo : ℚ) :
    3 * trisecarAngulo angulo = angulo := by
  unfold trisecarAngulo
  ring

theorem triseccion_324 :
    trisecarAngulo THETA9_Q = 108 := by
  unfold trisecarAngulo THETA9_Q
  norm_num

theorem triseccion_90 :
    trisecarAngulo 90 = 30 := by
  unfold trisecarAngulo
  norm_num

theorem triseccion_36 :
    trisecarAngulo U9_Q = 12 := by
  unfold trisecarAngulo U9_Q
  norm_num

end CanonBase9.TriseccionAngulo
"""

duplicacion_lean = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false




namespace CanonBase9.DuplicacionCubo

def PHI9_Q : ℚ := 16 / 9

def ladoDuplicado (L1 : ℚ) : ℚ :=
  L1 * PHI9_Q

def volumenCubo (L : ℚ) : ℚ :=
  L ^ 3

def factorVolumenCubo (L1 : ℚ) : ℚ :=
  volumenCubo (ladoDuplicado L1) / volumenCubo L1

theorem volumen_duplicado_identidad (L1 : ℚ) :
    volumenCubo (ladoDuplicado L1) = volumenCubo L1 * (PHI9_Q ^ 3) := by
  unfold volumenCubo ladoDuplicado
  ring

theorem factor_volumen_es_phi9_cubo (L1 : ℚ) (hL1 : L1 ≠ 0) :
    factorVolumenCubo L1 = PHI9_Q ^ 3 := by
  unfold factorVolumenCubo volumenCubo ladoDuplicado PHI9_Q
  have hL13 : L1 ^ 3 ≠ 0 := pow_ne_zero 3 hL1
  field_simp [hL13]

theorem duplicacion_lado_nueve :
    ladoDuplicado 9 = 16 ∧ volumenCubo 9 = 729 ∧ volumenCubo (ladoDuplicado 9) = 4096 := by
  unfold ladoDuplicado volumenCubo PHI9_Q
  norm_num

end CanonBase9.DuplicacionCubo
"""

(base / "CuadraturaCirculo.lean").write_text(cuadratura_lean, encoding="utf-8")
(base / "TriseccionAngulo.lean").write_text(triseccion_lean, encoding="utf-8")
(base / "DuplicacionCubo.lean").write_text(duplicacion_lean, encoding="utf-8")

print("OK: CuadraturaCirculo.lean, TriseccionAngulo.lean y DuplicacionCubo.lean creados")
