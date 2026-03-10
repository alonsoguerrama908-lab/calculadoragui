from PyQt5 import QtWidgets, uic
from clases.grados import Grados

class VentanaGrados(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_ejercicio4.ui", self)
        self.show()

        self.boton_convertir.clicked.connect(self.botonConvertirClick)

    def botonConvertirClick(self):
        GF = float(self.edit_fahrenheit.text())

        ejercicio = Grados(GF)
        ejercicio.convertir()

        self.label_resultado.setText(str(ejercicio.GC))