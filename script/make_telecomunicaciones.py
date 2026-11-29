import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.Telecomunicaciones

def PI9_Q : __Q__ := 256 / 81
def PHI9_Q : __Q__ := 16 / 9
def F_REF_9 : __Q__ := 40
def U9_Q : __Q__ := 36
def THETA9_Q : __Q__ := 324

def anchoBandaAM (fm : __Q__) : __Q__ :=
  2 * fm

def anchoBandaFM (beta fm : __Q__) : __Q__ :=
  2 * (beta + 1) * fm

def relacionSNR (pSenal pRuido : __Q__) : __Q__ :=
  pSenal / pRuido

def gananciaAntena (aEfectiva lambda_ : __Q__) : __Q__ :=
  4 * PI9_Q * aEfectiva / lambda_ ^ 2

def potenciaRecibida (pt gt gr lambda_ d : __Q__) : __Q__ :=
  pt * gt * gr * (lambda_ / (4 * PI9_Q * d)) ^ 2

def perdidaEspacioLibreCuadrado (d f : __Q__) : __Q__ :=
  (d * f) ^ 2

def modeloHataSimplificado (f hb hm d : __Q__) : __Q__ :=
  d / (hb * hm * f)

def eficienciaEspectral (rb b : __Q__) : __Q__ :=
  rb / b

def throughput (rb per : __Q__) : __Q__ :=
  rb * (1 - per)

theorem ancho_banda_fm_en_cero_beta (fm : __Q__) :
    anchoBandaFM 0 fm = anchoBandaAM fm := by
  unfold anchoBandaFM anchoBandaAM
  ring

theorem throughput_sin_error (rb : __Q__) :
    throughput rb 0 = rb := by
  unfold throughput
  ring

theorem perdida_espacio_libre_conmutativa (d f : __Q__) :
    perdidaEspacioLibreCuadrado d f = perdidaEspacioLibreCuadrado f d := by
  unfold perdidaEspacioLibreCuadrado
  ring

theorem eficiencia_espectral_coherente (b eta : __Q__) (hb : b ≠ 0) :
    eficienciaEspectral (eta * b) b = eta := by
  unfold eficienciaEspectral
  field_simp [hb]

end CanonBase9.Telecomunicaciones
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/Telecomunicaciones.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/Telecomunicaciones.lean escrito")
