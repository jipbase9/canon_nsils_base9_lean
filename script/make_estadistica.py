import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Estadistica

def MU_9 : __Q__ := 81 / 2
def SIGMA_9 : __Q__ := 1 / 9
def NIVEL_CONFIANZA_9 : __Q__ := 9 / 10
def PHI9_Q : __Q__ := 16 / 9

def mediaRacional (xs : List __Q__) : __Q__ :=
  if xs.length = 0 then 0 else xs.sum / (xs.length : __Q__)

def sumaCuadradosDesvios (xs : List __Q__) (mu : __Q__) : __Q__ :=
  (xs.map (fun x => (x - mu) ^ 2)).sum

def varianzaBaseRacional (xs : List __Q__) : __Q__ :=
  if xs.length = 0 then 0 else sumaCuadradosDesvios xs (mediaRacional xs) / (xs.length : __Q__)

def rangoRacional (minVal maxVal : __Q__) : __Q__ :=
  maxVal - minVal

theorem media_racional_ejemplo :
    mediaRacional [2, 4, 6] = 4 := by
  unfold mediaRacional
  norm_num

theorem varianza_base_constante :
    varianzaBaseRacional [5, 5, 5, 5] = 0 := by
  unfold varianzaBaseRacional sumaCuadradosDesvios mediaRacional
  norm_num

theorem rango_racional_simetrico (a b : __Q__) :
    rangoRacional a b + rangoRacional b a = 0 := by
  unfold rangoRacional
  ring

end CanonBase9.Estadistica
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Estadistica.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Estadistica.lean escrito")
