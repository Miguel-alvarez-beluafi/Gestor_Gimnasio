from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget

from Estilos import estilos
from data import database


class ui_nueva_sesion(QWidget):
    def __init__(self):
        super().__init__()

        self.ult_serie=0


        # Nueva sesión
        self.sesion_layout = QGridLayout(self)
        self.sesion_layout.setRowStretch(7, 1) #Solución para el problema del espacio consultada a la IA
        self.texto_sesion = QLabel("NUEVO EJERCICIO")
        ##Elegir ejercicio
        txt_familia = QLabel("Familia:")
        self.insert_familia = QComboBox()
        self.opciones_familia()
        txt_ejercicio = QLabel("Ejercicio:")
        self.insert_ejercicio = QComboBox()
        self.opciones_ejercicio()
        self.insert_familia.currentIndexChanged.connect(self.opciones_ejercicio)

        self.sesion_layout.addWidget(txt_familia, 1, 0)
        self.sesion_layout.addWidget(txt_ejercicio, 2, 0)
        ###self.insert_ejercicio se agrega en la función de añadir repeticiones para que su contenido se adapte


        ##Series
        self.series={}
        ##Repeticiones
        self.repes={}
        texto_sesion = QLabel("Repeticiones")
        self.sesion_layout.addWidget(texto_sesion, 4, 0)
        ##Peso
        self.pesos={}
        txt_peso = QLabel("Peso en Kg")
        self.sesion_layout.addWidget(txt_peso, 5, 0)
        ##Guardar
        self.btn_agregar = QPushButton("Añadir serie")
        self.btn_agregar.setStyleSheet(estilos.boton_normal)
        self.btn_guardar = QPushButton("Guardar ejercicio")
        self.btn_guardar.setStyleSheet(estilos.boton_azul)

        self.btn_agregar.clicked.connect(self.nueva_serie)

        ###Generación de la primera seríe e inclusión de elementos adaptativos
        self.nueva_serie()

    def nueva_serie(self):
        self.ult_serie+=1
        ##Adaptar el tamaño de los elementos fijos
        self.sesion_layout.addWidget(self.insert_familia, 1, 1, 1, self.ult_serie)
        self.sesion_layout.addWidget(self.insert_ejercicio, 2, 1, 1, self.ult_serie)
        self.sesion_layout.addWidget(self.btn_agregar, 6, self.ult_serie-1)
        self.sesion_layout.addWidget(self.btn_guardar, 6, self.ult_serie)
        self.sesion_layout.addWidget(self.texto_sesion, 0, 0, 1, 5)

        ##generar el nuevo elemento
        self.series[self.ult_serie] = QLabel(f"Serie {self.ult_serie}")
        self.sesion_layout.addWidget(self.series[self.ult_serie], 3, self.ult_serie)
        self.repes[self.ult_serie] = QSpinBox()
        self.sesion_layout.addWidget(self.repes[self.ult_serie], 4, self.ult_serie)
        self.pesos[self.ult_serie] = QSpinBox()
        self.sesion_layout.addWidget(self.pesos[self.ult_serie], 5, self.ult_serie)

    def opciones_familia(self):
        familias=database.extraer_familia()
        nombres=['Todas']
        for familia in familias:
            nombres.append(familia[1])
        self.insert_familia.addItems(nombres)

    def opciones_ejercicio(self):
        print('Cambiando ejercicios:'+self.insert_familia.currentText())
        ejercicios= database.extraer_ejercicio(self.insert_familia.currentText())
        nombres=[]

        for ejercicio in ejercicios:
            nombres.append(ejercicio[1])
        self.insert_ejercicio.clear()
        self.insert_ejercicio.addItems(nombres)