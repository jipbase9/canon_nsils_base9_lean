import pathlib

body = """import CanonBase9.Basic
import CanonBase9.Fisica
import CanonBase9.Cuantica
import CanonBase9.Grafo
import CanonBase9.TeoriaNumeros
import CanonBase9.Calculo
import CanonBase9.Automatizacion
import CanonBase9.ComputacionCuantica
import CanonBase9.ControlAutomatico
import CanonBase9.TensorTorsion
import CanonBase9.AlgebraHelicoidal
import CanonBase9.AlgebraAbstracta
import CanonBase9.AlgebraLineal
import CanonBase9.Algoritmos
import CanonBase9.AnalisisComplejo
import CanonBase9.Cosmologia
import CanonBase9.Criptografia
import CanonBase9.Dualidad
import CanonBase9.DinamicaFluidos
import CanonBase9.Electronica
import CanonBase9.Electromagnetismo
import CanonBase9.EcuacionesParciales
import CanonBase9.EcuacionesDiferenciales
import CanonBase9.Numero
import CanonBase9.Operaciones
import CanonBase9.Optimizacion
import CanonBase9.OsciladorHelicoidal
import CanonBase9.Probabilidad
import CanonBase9.ProcesamientoSenales
import CanonBase9.Proyeccion
import CanonBase9.Telecomunicaciones
import CanonBase9.TeoriaCategorias
import CanonBase9.TeoriaInformacion
import CanonBase9.TeoriaKnots
import CanonBase9.TeoriaMedida
import CanonBase9.TeoriaPruebas
import CanonBase9.TeoriaRepresentaciones
import CanonBase9.Termodinamica
import CanonBase9.TiempoHelicoidal
import CanonBase9.Topologia
import CanonBase9.Trigonometria

set_option linter.style.header false
set_option linter.style.docString false
set_option linter.style.whitespace false

/-!
Módulo `CanonBase9` del framework Canon Base 9 en aritmética exacta.
-/
"""

pathlib.Path("CanonBase9.lean").write_text(body, encoding="utf-8")
print("OK: CanonBase9.lean actualizado")
