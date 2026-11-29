Q = "\u211a"
Z = "\u2124"

code = f"""import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace CanonBase9.ComputacionCuantica

def PHI9_Q : {Q} := 16 / 9
def PI9_Q : {Q} := 256 / 81
def THETA9_Q : {Q} := 324
def E9_Q : {Q} := 9

def SEMILLA_9_QC : {Z} := 42
def ANGULO_ROTACION_9 : {Q} := 36

def dimensionEspacio (nQubits : Nat) : Nat :=
  2 ^ nQubits

def esConstanteDeutsch (f0 f1 : {Z}) : Bool :=
  f0 == f1

def bitsClasicosTeleportacion : Nat := 2

def fasePuertaT : {Q} := PI9_Q / 4

theorem espacio_un_qubit :
    dimensionEspacio 1 = 2 := by
  unfold dimensionEspacio
  rfl

theorem espacio_dos_qubits :
    dimensionEspacio 2 = 4 := by
  unfold dimensionEspacio
  rfl

theorem deutsch_constante_ejemplo :
    esConstanteDeutsch 1 1 = true := by
  unfold esConstanteDeutsch
  decide

theorem deutsch_balanceada_ejemplo :
    esConstanteDeutsch 0 1 = false := by
  unfold esConstanteDeutsch
  decide

theorem fase_puerta_t_exacta :
    fasePuertaT = 64 / 81 := by
  unfold fasePuertaT PI9_Q
  norm_num

theorem teleportacion_dos_bits :
    bitsClasicosTeleportacion = 2 := by
  unfold bitsClasicosTeleportacion
  rfl

end CanonBase9.ComputacionCuantica
"""

with open("CanonBase9/ComputacionCuantica.lean", "w", encoding="utf-8") as f:
    f.write(code)