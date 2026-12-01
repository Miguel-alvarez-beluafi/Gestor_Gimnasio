from PySide6.QtCore import Signal
from PySide6.QtGui import QIntValidator
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget, \
    QTableWidgetItem, QMessageBox
from data import database
class ui_elegir_usuario(QWidget):

    elegir_usuario=Signal(object)

    def __init__(self):
        super().__init__()
        elegir_layout = QVBoxLayout(self)
        titulo = QLabel("ELEGIR USUARIO")
        elegir_layout.addWidget(titulo)
        # OPCIONES DE TABLA

        ##Buscar
        buscar = QHBoxLayout()
        self.buscar_input = QLineEdit()
        self.buscar_input.setPlaceholderText("Introduce el nombre del usuario")
        self.id_input = QLineEdit()
        self.id_input.setValidator(QIntValidator())
        self.id_input.setPlaceholderText("Introduce el ID del usuario")
        buscar_boton = QPushButton("Buscar")

        buscar_boton.clicked.connect(self.buscar_lista)

        buscar.addWidget(self.buscar_input)
        buscar.addWidget(self.id_input)
        buscar.addWidget(buscar_boton)

        ##PAsar páginas
        paginas = QHBoxLayout()
        pagina_anterior = QPushButton("Anterior")
        pagina_siguiente = QPushButton("Siguiente")

        paginas.addWidget(pagina_anterior)
        paginas.addWidget(pagina_siguiente)

        ##Contenedor de als opciones
        opciones = QVBoxLayout()
        opciones.addLayout(buscar)
        opciones.addLayout(paginas)

        elegir_layout.addLayout(opciones)

        # TABLA
        ##Configurar tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(2)
        self.tabla.setHorizontalHeaderLabels(["Ususario", "ID"])

        ##Habilitar selección en tabla
        self.tabla.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabla.setSelectionMode(QTableWidget.SingleSelection)
        ##Agregar tabla al layout
        elegir_layout.addWidget(self.tabla)
        # BOTONES
        btnElegirElegir = QPushButton("Elegir")
        btnElegirEliminar = QPushButton("Eliminar")
        btnElegirEliminar.setStyleSheet("background-color: red; color: white;")
        btnElegirElegir.setStyleSheet("background-color: blue; color: white;")


        btnElegirEliminar.clicked.connect(self.eliminar_usuario)
        btnElegirElegir.clicked.connect(self.cambiar_usuario)


        optElegirUsuario = QHBoxLayout()
        optElegirUsuario.addWidget(btnElegirElegir)
        optElegirUsuario.addWidget(btnElegirEliminar)

        elegir_layout.addLayout(optElegirUsuario)

        self.buscar_lista()

    def buscar_lista(self):
        datos={}


        if self.buscar_input.text()!='':
            datos["nombre"] = self.buscar_input.text()
        if self.id_input.text() != '':
            datos["id"] = int(self.id_input.text())
        usuarios=database.lista_usuarios(datos)

        if not usuarios or len(usuarios)==0:
            QMessageBox.warning(self, "Sin resultados", "No se ha encontrado ningun registro con los datos que has indicado")
            return

        self.tabla.setRowCount(0)

        for nombre, id_usuario in usuarios:
            fila=self.tabla.rowCount()
            self.tabla.insertRow(fila)

            self.tabla.setItem(fila, 0, QTableWidgetItem(nombre))
            self.tabla.setItem(fila, 1, QTableWidgetItem(str(id_usuario)))

    def eliminar_usuario(self):
        ##Mensaje generado con la IA al estilo de un confirm() de JS
        respuesta = QMessageBox.question(
            self,
            "Confirmar",
            "¿Seguro que quieres eliminar el usuario?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            fila_seleccionada=self.tabla.currentRow()
            if fila_seleccionada == -1:
                QMessageBox.warning(self, "Error", "No se ha elegido ningún usuario")
                return
            id_usuario=self.tabla.item(fila_seleccionada, 1).text()
            database.eliminar_usuario(id_usuario)
            self.buscar_lista()

    def cambiar_usuario(self):
        respuesta = QMessageBox.question(
            self,
            "Confirmar",
            "¿Seguro que quieres cambiar de usuario?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            fila_seleccionada = self.tabla.currentRow()
            if fila_seleccionada == -1:
                QMessageBox.warning(self, "Error", "No se ha elegido ningún usuario")
                return
            id_usuario = self.tabla.item(fila_seleccionada, 1).text()
            self.elegir_usuario.emit({"user": id_usuario})
            QMessageBox.information(self, "Usuario cambiado", "Usuario cambiado correctamente")
