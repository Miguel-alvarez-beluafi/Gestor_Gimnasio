from PySide6.QtCore import Signal
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget


class ui_registrar_usuario(QWidget):

    form_usuario=Signal(object)

    def __init__(self, modo, user, parent=None):


        super().__init__(parent)
        self.user=user
        registro_layout = QVBoxLayout(self)
        titulo = QLabel("REGISTRAR USUARIO" if modo=='nuevo'else"DATOS PERSONALES")
        registro_layout.addWidget(titulo)
        ##Grid

        grid_registro = QGridLayout()

        ###Definir tamaño de las columnas
        grid_registro.setColumnStretch(0, 1)
        grid_registro.setColumnStretch(1, 1)
        grid_registro.setColumnStretch(2, 1)

        ###Labels
        n_nombre_label = QLabel("Nombre")
        grid_registro.addWidget(n_nombre_label, 0, 0)
        n_apellidos_label = QLabel("Apellidos")
        grid_registro.addWidget(n_apellidos_label, 0, 1)
        n_telefono_label = QLabel("Teléfono")
        grid_registro.addWidget(n_telefono_label, 2, 0)
        n_direccion_label = QLabel("Direccion")
        grid_registro.addWidget(n_direccion_label, 4, 0)
        n_email_label = QLabel("E-mail")
        grid_registro.addWidget(n_email_label, 2, 1)
        n_edad_label = QLabel("Edad")
        grid_registro.addWidget(n_edad_label, 6, 0)
        n_alto_label = QLabel("Estatura")
        grid_registro.addWidget(n_alto_label, 6, 1)
        n_genero_label = QLabel("Género")
        grid_registro.addWidget(n_genero_label, 6, 2)
        n_notas_label = QLabel("Observaciones")
        grid_registro.addWidget(n_notas_label, 8, 0)
        ###Inputs
        ipt_name = QLineEdit()
        grid_registro.addWidget(ipt_name, 1, 0)
        ipt_apellido = QLineEdit()
        grid_registro.addWidget(ipt_apellido, 1, 1, 1, 2)
        ipt_tlfn = QLineEdit()
        ipt_tlfn.setMaxLength(9)
        grid_registro.addWidget(ipt_tlfn, 3, 0)
        ipt_direccion = QLineEdit()
        grid_registro.addWidget(ipt_direccion, 5, 0, 1, 3)
        ipt_mail = QLineEdit()
        grid_registro.addWidget(ipt_mail, 3, 1, 1, 2)
        ipt_edad = QSpinBox()
        grid_registro.addWidget(ipt_edad, 7, 0)
        ipt_alto = QDoubleSpinBox()
        grid_registro.addWidget(ipt_alto, 7, 1)
        ipt_alto.setDecimals(2)
        ipt_genero = QComboBox()
        ipt_genero.addItems(['Masculino', 'Femenino', 'Otros'])
        grid_registro.addWidget(ipt_genero, 7, 2)
        ipt_notas = QPlainTextEdit()
        grid_registro.addWidget(ipt_notas, 9, 0, 2, 3)

        registro_layout.addLayout(grid_registro)

        guardar = QPushButton("Guardar")
        guardar.clicked.connect(self.on_guardar)

        registro_layout.addWidget(guardar)

    def on_guardar(self):
        self.user+=1
        self.form_usuario.emit({"user":self.user})
