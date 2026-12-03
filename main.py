import PySide6.QtCore
from PySide6.QtCore import QLine
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMainWindow, QWidget, QMenuBar, QMenu, QApplication, QLabel, QVBoxLayout, QLineEdit, \
    QGridLayout, QSpinBox, QPushButton, QHBoxLayout, QDateEdit, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTableWidget
from views import nuevaSesion, ultimaSesion, guardarUsuario, fichaUsuario, elegirUsusario
from data import database
class MainWindow(QMainWindow):

    user=1

    def __init__(self):
        super().__init__()
        ##self.setGeometry(100, 100, 600, 700)
        self.crear_inicio()
        self.nombre_ventana()
        self.establecer_vista('nuevo_usuario')

        #MENÚ
    def crear_inicio(self):
        menu_bar=QMenuBar()
        self.setMenuBar(menu_bar)

        #Opciones del Menú

        ## Sesiones
        entrenamiento_menu=QMenu("Sesión")
        nueva_sesion=QAction("Nueva sesión", self)
        buscar_sesion=QAction("Buscar sesión", self)

        nueva_sesion.triggered.connect(lambda: self.establecer_vista('nueva_sesion'))
        buscar_sesion.triggered.connect(lambda: self.establecer_vista('ultima_sesion'))

        entrenamiento_menu.addAction(nueva_sesion)
        entrenamiento_menu.addAction(buscar_sesion)


        menu_bar.addMenu(entrenamiento_menu)

        ##Deportistas
        deportista_menu=QMenu("Deportista")
        mostrar_resultados=QAction("Mostrar ficha", self)
        cambiar_deportista=QAction("Elegir", self)
        nuevo_deportista=QAction("Registrar", self)

        nuevo_deportista.triggered.connect(lambda: self.establecer_vista('nuevo_usuario'))
        cambiar_deportista.triggered.connect(lambda: self.establecer_vista('elegir_usuario'))
        mostrar_resultados.triggered.connect(lambda: self.establecer_vista('ficha_usuario'))

        deportista_menu.addAction(mostrar_resultados)
        deportista_menu.addAction(cambiar_deportista)
        deportista_menu.addAction(nuevo_deportista)

        menu_bar.addMenu(deportista_menu)

    def establecer_vista(self, vista):
        match vista:
            case "nueva_sesion":
                self.n_s_view= nuevaSesion.ui_nueva_sesion(user=self.user)
                self.setCentralWidget(self.n_s_view)
            case "ultima_sesion":
                self.u_s_view= ultimaSesion.ui_ultima_sesion()
                self.setCentralWidget(self.u_s_view)
            case "nuevo_usuario":
                self.n_usuario=guardarUsuario.ui_registrar_usuario(modo="nuevo", user=self.user)
                self.setCentralWidget(self.n_usuario)
                self.n_usuario.form_usuario.connect(self.cambiar_usuario)
            case "ficha_usuario":
                self.f_usuario=fichaUsuario.ui_ficha_usuario(user=self.user)
                self.setCentralWidget(self.f_usuario)
            case "elegir_usuario":
                self.e_usuario=elegirUsusario.ui_elegir_usuario()
                self.setCentralWidget(self.e_usuario)
                self.e_usuario.elegir_usuario.connect(self.cambiar_usuario)

    def cambiar_usuario(self, datos):
        print("Cambiando usuario..."+str(datos["user"]))
        self.user=datos["user"]
        self.nombre_ventana()
    def nombre_ventana(self):
        self.setWindowTitle("Cibergimnasio | Usuario "+str(self.user))
if __name__=="__main__":
    app=QApplication()
    ventana=MainWindow()
    ventana.show()
    database.crear_tablas()
    app.exec()