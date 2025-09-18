import sys
from PySide6.QtWidgets import QApplication

from app.models.usuarios_modelo import UsuariosModelo
from app.vista.login_vista import LoginVista
from app.controllers.login_controlador import LoginControlador

if __name__ == '__main__':
    app = QApplication(sys.argv)

    login_modelo = UsuariosModelo()
    login_vista = LoginVista()
    login_controlador = LoginControlador(login_modelo)

    login_vista.set_controlador(login_controlador)
    login_controlador.set_vista(login_vista)

    sys.exit(app.exec())