from PyQt5 import QtWidgets, uic
from clases.distanciaentrenumeros import Distancia

class VentanaDistancia(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_distancia.ui", self)
        self.show()

        self.boton_calcular.clicked.connect(self.botonCalcularClick)

    def botonCalcularClick(self):
        num1 = float(self.edit_numero1.text())
        num2 = float(self.edit_numero2.text())

        ejercicio = Distancia(num1, num2)
        ejercicio.calcularDistancia()

        self.label_resultado.setText(str(ejercicio.distancia))