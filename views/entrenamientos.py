from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget

import Estilos.estilos
from Estilos import estilos
from data import database

class ui_mostrar_entrenamiento(QWidget):
    def __init__(self, user, fecha, parent=None):
        super().__init__(parent)

        entrenamiento = database.extraer_series(user, fecha)
        print(entrenamiento)
        entre_container=QVBoxLayout(self)
        self.setStyleSheet(estilos.entrenamientos)

        for ejercicio, series in entrenamiento.items():
            ejer_cont_widget = QWidget()
            ejer_cont_widget.setObjectName('ejercicio')
            ejer_cont_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

            ejer_container=QVBoxLayout(ejer_cont_widget)
            ejer_container.addStretch()
            titulo=QLabel(ejercicio)
            titulo.setObjectName('titulo_ejercicio')
            ejer_container.addWidget(titulo)
            series_container=QHBoxLayout()
            #series_container.addStretch()
            series_container.setObjectName('series_container')
            ejer_container.addLayout(series_container)
            for serie in series:
                dupla=QVBoxLayout()
                repes=QLabel(str(serie[1]))
                peso=QLabel(str(serie[0]))
                dupla.addWidget(repes)
                dupla.addWidget(peso)
                series_container.addLayout(dupla)
            entre_container.addWidget(ejer_cont_widget)
            series_container.addStretch()
            ejer_container.addStretch()






