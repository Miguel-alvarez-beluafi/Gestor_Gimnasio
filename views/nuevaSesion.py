from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget


class ui_nueva_sesion(QWidget):
    def __init__(self):
        super().__init__()
        # Nueva sesión
        sesion_layout = QGridLayout(self)
        sesion_layout.setRowStretch(6, 1) #Solución para el problema del espacio consultada a la IA
        texto_sesion = QLabel("NUEVA SESIÓN")
        sesion_layout.addWidget(texto_sesion, 0, 0, 1, 5)
        ##Elegir ejercicio
        txt_ejercicio = QLabel("Ejercicio:")
        insert_ejercicio = QLineEdit()
        insert_ejercicio.setPlaceholderText("Nombre del ejercicio")
        sesion_layout.addWidget(txt_ejercicio, 1, 0)
        sesion_layout.addWidget(insert_ejercicio, 1, 1, 1, 4)

        ##Series

        txt_serie1 = QLabel("Serie 1")
        sesion_layout.addWidget(txt_serie1, 2, 1)
        txt_serie2 = QLabel("Serie 2")
        sesion_layout.addWidget(txt_serie2, 2, 2)
        txt_serie3 = QLabel("Serie 3")
        sesion_layout.addWidget(txt_serie3, 2, 3)
        txt_serie4 = QLabel("Serie 4")
        sesion_layout.addWidget(txt_serie4, 2, 4)

        ##Repeticiones
        texto_sesion = QLabel("Repeticiones")
        sesion_layout.addWidget(texto_sesion, 3, 0)
        serie_1 = QSpinBox()
        sesion_layout.addWidget(serie_1, 3, 1)
        serie_2 = QSpinBox()
        sesion_layout.addWidget(serie_2, 3, 2)
        serie_3 = QSpinBox()
        sesion_layout.addWidget(serie_3, 3, 3)
        serie_4 = QSpinBox()
        sesion_layout.addWidget(serie_4, 3, 4)

        ##Peso
        txt_peso = QLabel("Peso en Kg")
        sesion_layout.addWidget(txt_peso, 4, 0)
        peso_1 = QSpinBox()
        sesion_layout.addWidget(peso_1, 4, 1)
        peso_2 = QSpinBox()
        sesion_layout.addWidget(peso_2, 4, 2)
        peso_3 = QSpinBox()
        sesion_layout.addWidget(peso_3, 4, 3)
        peso_4 = QSpinBox()
        sesion_layout.addWidget(peso_4, 4, 4)

        ##Guardar

        btn_guardar = QPushButton("Guardar Ejercicio")
        sesion_layout.addWidget(btn_guardar, 5, 4)
