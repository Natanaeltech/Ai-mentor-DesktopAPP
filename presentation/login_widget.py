from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtCore import pyqtSignal

class LoginWidget(QWidget):
    login_success = pyqtSignal(object)
    register_request = pyqtSignal()

    def __init__(self, auth_service):
        super().__init__()
        self.auth_service = auth_service
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Connexion"))
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Email")
        layout.addWidget(self.email_edit)
        self.pw_edit = QLineEdit()
        self.pw_edit.setPlaceholderText("Mot de passe")
        self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.pw_edit)
        login_btn = QPushButton("Se connecter")
        login_btn.clicked.connect(self.login)
        layout.addWidget(login_btn)
        reg_btn = QPushButton("Créer un compte")
        reg_btn.clicked.connect(self.register_request.emit)
        layout.addWidget(reg_btn)
        self.setLayout(layout)

    def login(self):
        email = self.email_edit.text()
        password = self.pw_edit.text()
        try:
            user = self.auth_service.login(email, password)
            self.login_success.emit(user)
        except Exception as e:
            QMessageBox.warning(self, "Erreur", str(e))
