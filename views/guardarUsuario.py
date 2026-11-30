from PySide6.QtCore import Signal, QDate
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget
from data import database

class ui_registrar_usuario(QWidget):

    form_usuario=Signal(object)

    def __init__(self, modo, user, parent=None):


        super().__init__(parent)
        self.user=user
        self.modo=modo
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
        n_edad_label = QLabel("Nacimiento")
        grid_registro.addWidget(n_edad_label, 6, 0)
        n_alto_label = QLabel("Estatura")
        grid_registro.addWidget(n_alto_label, 6, 1)
        n_genero_label = QLabel("Género")
        grid_registro.addWidget(n_genero_label, 6, 2)
        n_notas_label = QLabel("Observaciones")
        grid_registro.addWidget(n_notas_label, 8, 0)
        ###Inputs
        self.ipt_name = QLineEdit()
        grid_registro.addWidget(self.ipt_name, 1, 0)
        self.ipt_apellido = QLineEdit()
        grid_registro.addWidget(self.ipt_apellido, 1, 1, 1, 2)
        self.ipt_tlfn = QLineEdit()
        self.ipt_tlfn.setMaxLength(9)
        grid_registro.addWidget(self.ipt_tlfn, 3, 0)
        self.ipt_direccion = QLineEdit()
        grid_registro.addWidget(self.ipt_direccion, 5, 0, 1, 3)
        self.ipt_mail = QLineEdit()
        grid_registro.addWidget(self.ipt_mail, 3, 1, 1, 2)
        self.ipt_nacimiento = QDateEdit()
        grid_registro.addWidget(self.ipt_nacimiento, 7, 0)
        self.ipt_alto = QDoubleSpinBox()
        grid_registro.addWidget(self.ipt_alto, 7, 1)
        self.ipt_alto.setDecimals(2)
        self.ipt_genero = QComboBox()
        self.ipt_genero.addItems(['Masculino', 'Femenino', 'Otros'])
        grid_registro.addWidget(self.ipt_genero, 7, 2)
        self.ipt_notas = QPlainTextEdit()
        grid_registro.addWidget(self.ipt_notas, 9, 0, 2, 3)

        registro_layout.addLayout(grid_registro)

        self.rellenar_inputs()

        guardar = QPushButton("Guardar" if self.modo=='nuevo' else "Guardar cambios")
        guardar.clicked.connect(self.on_guardar)

        registro_layout.addWidget(guardar)

    def rellenar_inputs(self):
        if self.modo=='nuevo':
            self.ipt_name.setPlaceholderText("Nombre")
            self.ipt_apellido.setPlaceholderText("Apellidos")
            self.ipt_tlfn.setPlaceholderText("Telefono")
            self.ipt_direccion.setPlaceholderText("Dirección postal")
            self.ipt_mail.setPlaceholderText("Correo electrónico")
            self.ipt_notas.setPlaceholderText("Introduce información de interes")
        else:
            datos=database.extraer_usuario(self.user)
            self.ipt_name.setText(datos["nombre"])
            self.ipt_apellido.setText(datos["apellido"])
            self.ipt_tlfn.setText(str(datos["telefono"]))
            self.ipt_direccion.setText(datos["direccion"])
            self.ipt_mail.setText(datos["correo"])
            self.ipt_notas.setPlainText(datos["observaciones"])
            nacimiento = QDate.fromString(datos["nacimiento"], "dd-MM-yyyy")
            self.ipt_nacimiento.setDate(nacimiento)
            self.ipt_alto.setValue(datos["estatura"])
            self.ipt_genero.setCurrentText(datos["genero"])

    def on_guardar(self):
        formulario={
            "nombre": self.ipt_name.text(),
            "apellidos": self.ipt_apellido.text(),
            "telefono": self.ipt_tlfn.text(),
            "direccion": self.ipt_direccion.text(),
            "mail": self.ipt_mail.text(),
            "nacimiento":self.ipt_nacimiento.text(),
            "alto": self.ipt_alto.value(),
            "genero": self.ipt_genero.currentText(),
            "notas": self.ipt_notas.toPlainText()
        }
        if self.modo=='nuevo':
            self.user=database.guardar_usuario(formulario)
            self.form_usuario.emit({"user":self.user})
        else:
            formulario["id"]=self.user
            database.actualizar_usuario(formulario)
