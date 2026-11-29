import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Probabilidad

def MU_9 : __Q__ := 81 / 2
def SIGMA_9 : __Q__ := 1 / 9
def E9_PROB : __Q__ := 9
def PI9_Q : __Q__ := 256 / 81
def PHI9_Q : __Q__ := 16 / 9

def probabilidadCondicional (pAyB pB : __Q__) : __Q__ :=
  pAyB / pB

def teoremaBayes (pBDadoA pA pB : __Q__) : __Q__ :=
  (pBDadoA * pA) / pB

def probabilidadComplemento (pA : __Q__) : __Q__ :=
  1 - pA

def probabilidadUnion (pA pB pAyB : __Q__) : __Q__ :=
  pA + pB - pAyB

def probabilidadInterseccion (pA pBDadoA : __Q__) : __Q__ :=
  pBDadoA * pA

theorem complemento_suma_uno (pA : __Q__) :
    pA + probabilidadComplemento pA = 1 := by
  unfold probabilidadComplemento
  ring

theorem union_conjunta_simetrica (pA pB pAyB : __Q__) :
    probabilidadUnion pA pB pAyB = probabilidadUnion pB pA pAyB := by
  unfold probabilidadUnion
  ring

theorem bayes_coherencia_interseccion (pBDadoA pA pB : __Q__) (hpB : pB ≠ 0) :
    teoremaBayes pBDadoA pA pB * pB = probabilidadInterseccion pA pBDadoA := by
  unfold teoremaBayes probabilidadInterseccion
  field_simp [hpB]

theorem media_es_cuarenta_y_medio :
    MU_9 = 81 / 2 := by
  unfold MU_9
  norm_num

end CanonBase9.Probabilidad
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Probabilidad.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Probabilidad.lean escrito")
