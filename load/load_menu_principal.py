from PyQt5 import QtWidgets, uic
from load.load_ventana_calculadora import VentanaCalculadora
from load.load_ventana_grados import VentanaGrados
from load.load_distancia_entrenumeros import VentanaDistancia

class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/menu_principal.ui",self)
        self.showMaximized()
        self.show()
        self.actionCalculadora.triggered.connect(self.ingresarCalculadora)
        self.actionSalir.triggered.connect(self.salir)
        self.actionGrados.triggered.connect(self.ingresarGrados)
        self.actionDistancia_entre_Numeros.triggered.connect(self.ingresarDistancia)

    def ingresarCalculadora(self):
        calculadora= VentanaCalculadora()
        calculadora.exec()

    def ingresarGrados(self):
        grados= VentanaGrados()
        grados.exec()

    def ingresarDistancia(self):
        distancia= VentanaDistancia()
        distancia.exec()


    def salir(self):
        self.close()


        