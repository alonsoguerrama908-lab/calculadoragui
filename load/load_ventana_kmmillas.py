from PyQt5 import QtWidgets, uic
from clases.millas import Millas

class VentanaMillas(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_millas.ui", self)
        self.show()

        self.boton_convertir.clicked.connect(self.botonConvertirClick)

    def botonConvertirClick(self):
        millas = float(self.edit_millas.text())

        conversion = Millas(millas)
        conversion.convertir()

        self.label_resultado.setText(str(conversion.km))
