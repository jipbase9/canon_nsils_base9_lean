import pathlib

q_sym = chr(0x211A)
z_sym = chr(0x2124)

body = """import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.TeoriaKnots

def PI9_Q : __Q__ := 256 / 81

def crucesTrivial : __Z__ := 0
def crucesTrefoil : __Z__ := 3
def crucesFiguraOcho : __Z__ := 4
def crucesCinco : __Z__ := 5

def generoTrivial : __Z__ := 0
def generoTrefoil : __Z__ := 1
def generoFiguraOcho : __Z__ := 1
def generoCinco : __Z__ := 2

def crucesHopf : __Z__ := 2
def crucesBorromeo : __Z__ := 6

def enlaceHopfNum : __Z__ := 1
def enlaceBorromeoNum : __Z__ := 0

def sumaConectadaCruces (c1 c2 : __Z__) : __Z__ :=
  c1 + c2

theorem suma_conectada_conmutativa (c1 c2 : __Z__) :
    sumaConectadaCruces c1 c2 = sumaConectadaCruces c2 c1 := by
  unfold sumaConectadaCruces
  ring

theorem suma_conectada_con_trivial (c : __Z__) :
    sumaConectadaCruces c crucesTrivial = c := by
  unfold sumaConectadaCruces crucesTrivial
  ring

theorem trefoil_mas_figura_ocho_cruces :
    sumaConectadaCruces crucesTrefoil crucesFiguraOcho = 7 := by
  unfold sumaConectadaCruces crucesTrefoil crucesFiguraOcho
  norm_num

theorem dos_pi9_exacto :
    2 * PI9_Q = 512 / 81 := by
  unfold PI9_Q
  norm_num

end CanonBase9.TeoriaKnots
""".replace("__Q__", q_sym).replace("__Z__", z_sym)

pathlib.Path("CanonBase9/TeoriaKnots.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9/TeoriaKnots.lean escrito")
