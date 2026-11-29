Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TensorTorsion

def BASE_9 : {Q} := 9
def THETA9_Q : {Q} := 324
def PHI9_Q : {Q} := 16 / 9
def PI9_Q : {Q} := 256 / 81
def F0_Q : {Q} := 81 / 2

def DENOMINADOR_DECIMAL_9 : {Q} := 1089 / 8
def PASOS_ESPIRAL_9 : {Q} := 11
def ALPHA9 : {Q} := BASE_9 / DENOMINADOR_DECIMAL_9

def torsionDesdeDecimal (denom : {Q}) : {Q} :=
  BASE_9 / denom

def torsionDesdePasos (pasos : {Q}) : {Q} :=
  8 / (pasos ^ 2)

def curvaturaTorsion (alpha : {Q} := ALPHA9) : {Q} :=
  BASE_9 * (alpha ^ 2)

def constanteCosmologica9 (alpha : {Q} := ALPHA9) : {Q} :=
  curvaturaTorsion alpha

def espinTorsion (alpha : {Q} := ALPHA9) : {Q} :=
  (1 / 2 : {Q}) * alpha

def frecuenciaTorsion9 (fBase : {Q} := F0_Q) (alpha : {Q} := ALPHA9) : {Q} :=
  fBase / alpha

def factorEspiralTorsion (kPasos : {Z}) (alpha : {Q} := ALPHA9) : {Q} :=
  (1 + alpha * (36 / THETA9_Q)) ^ kPasos

theorem alpha9_es_ocho_sobre_121 :
    ALPHA9 = 8 / 121 := by
  unfold ALPHA9 BASE_9 DENOMINADOR_DECIMAL_9
  norm_num

theorem alpha9_desde_pasos_11 :
    torsionDesdePasos PASOS_ESPIRAL_9 = ALPHA9 := by
  unfold torsionDesdePasos PASOS_ESPIRAL_9 ALPHA9 BASE_9 DENOMINADOR_DECIMAL_9
  norm_num

theorem curvatura_r9_exacta :
    curvaturaTorsion ALPHA9 = 576 / 14641 := by
  unfold curvaturaTorsion ALPHA9 BASE_9 DENOMINADOR_DECIMAL_9
  norm_num

theorem constante_cosmologica_igual_curvatura (alpha : {Q}) :
    constanteCosmologica9 alpha = curvaturaTorsion alpha := by
  unfold constanteCosmologica9
  rfl

theorem espin_torsion_exacto :
    espinTorsion ALPHA9 = 4 / 121 := by
  unfold espinTorsion ALPHA9 BASE_9 DENOMINADOR_DECIMAL_9
  norm_num

theorem frecuencia_torsion_exacta :
    frecuenciaTorsion9 F0_Q ALPHA9 = 49005 / 8 := by
  unfold frecuenciaTorsion9 F0_Q ALPHA9 BASE_9 DENOMINADOR_DECIMAL_9
  norm_num

theorem factor_espiral_paso_cero :
    factorEspiralTorsion 0 ALPHA9 = 1 := by
  unfold factorEspiralTorsion
  simp

theorem factor_espiral_paso_uno :
    factorEspiralTorsion 1 ALPHA9 = 1097 / 1089 := by
  unfold factorEspiralTorsion ALPHA9 BASE_9 DENOMINADOR_DECIMAL_9 THETA9_Q
  simp
  norm_num

end CanonBase9.TensorTorsion
"""

with open("CanonBase9/TensorTorsion.lean", "w", encoding="utf-8") as f:
    f.write(code)
