from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget

class ui_elegir_usuario(QWidget):
    def __init__(self):
        super().__init__()
        elegir_layout = QVBoxLayout(self)
        titulo = QLabel("REGISTRAR USUARIO")
        elegir_layout.addWidget(titulo)
        # OPCIONES DE TABLA

        ##Buscar
        buscar = QHBoxLayout()
        buscar_input = QLineEdit()
        buscar_input.setPlaceholderText("Introduce el nombre del usuario")
        buscar_boton = QPushButton("Buscar")

        buscar.addWidget(buscar_input)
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
        tabla = QTableWidget()
        tabla.setColumnCount(2)
        tabla.setHorizontalHeaderLabels(["Ususario", "ID"])
        ##Próximamente aquí irá el bucle que mostrará los datos.
        ##Agregar tabla al layout
        elegir_layout.addWidget(tabla)
        # BOTONES
        btnElegirElegir = QPushButton("Elegir")
        btnElegirEliminar = QPushButton("Eliminar")
        btnElegirEliminar.setStyleSheet("background-color: red; color: white;")

        optElegirUsuario = QHBoxLayout()
        optElegirUsuario.addWidget(btnElegirElegir)
        optElegirUsuario.addWidget(btnElegirEliminar)

        elegir_layout.addLayout(optElegirUsuario)

