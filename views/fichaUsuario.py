from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget
from views import guardarUsuario

class ui_ficha_usuario(QWidget):
    def __init__(self, user):
        super().__init__()
        ficha_layout = QVBoxLayout(self)
        tituloFicha = QLabel("USUARIO "+str(user))
        ficha_layout.addWidget(tituloFicha)

        self.f_datos=guardarUsuario.ui_registrar_usuario(modo="ficha", user=user)
        ficha_layout.addWidget(self.f_datos)
        # PRs
        ##Configuración
        subtitulo2Ficha = QLabel("Pesos Record")
        ficha_layout.addWidget(subtitulo2Ficha)

        tablaPrPers = QTableWidget()
        tablaPrPers.setColumnCount(3)
        tablaPrPers.setHorizontalHeaderLabels(["Ejercicio", "Repeticiones", "Peso"])
        ##Aquí irá la función que rellene la tabla
        ##mostrar en layout
        ficha_layout.addWidget(tablaPrPers)