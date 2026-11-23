from PySide6.QtWidgets import QHBoxLayout, QLabel, QDateEdit, QPushButton, QWidget


class ui_ultima_sesion (QWidget):
    def __init__(self):
        super().__init__()
        ##Elegir el día que quieres ver
        elegir_layout = QHBoxLayout(self)
        elegir_dia_titulo = QLabel("Elige un día")
        elegir_layout.addWidget(elegir_dia_titulo)
        elegir_dia_imput = QDateEdit()
        elegir_layout.addWidget(elegir_dia_imput)
        btn_elegir_ok = QPushButton("Buscar")
        elegir_layout.addWidget(btn_elegir_ok)
