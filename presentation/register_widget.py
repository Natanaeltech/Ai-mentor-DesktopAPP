from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtCore import pyqtSignal

class RegisterWidget(QWidget):
    registered = pyqtSignal()

    def __init__(self, auth_service):
        super().__init__()
        self.auth_service = auth_service
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Inscription"))
        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Nom d'utilisateur")
        layout.addWidget(self.username_edit)
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Email")
        layout.addWidget(self.email_edit)
        self.pw_edit = QLineEdit()
        self.pw_edit.setPlaceholderText("Mot de passe")
        self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.pw_edit)
        self.confirm_edit = QLineEdit()
        self.confirm_edit.setPlaceholderText("Confirmer le mot de passe")
        self.confirm_edit.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.confirm_edit)
        reg_btn = QPushButton("S'inscrire")
        reg_btn.clicked.connect(self.register)
        layout.addWidget(reg_btn)
        back_btn = QPushButton("Retour")
        back_btn.clicked.connect(self.registered.emit)
        layout.addWidget(back_btn)
        self.setLayout(layout)

    def register(self):
        if self.pw_edit.text() != self.confirm_edit.text():
            QMessageBox.warning(self, "Erreur", "Les mots de passe ne correspondent pas.")
            return
        try:
            self.auth_service.register(self.username_edit.text(), self.email_edit.text(), self.pw_edit.text())
            QMessageBox.information(self, "Succès", "Compte créé. Vous pouvez vous connecter.")
            self.registered.emit()
        except Exception as e:
            QMessageBox.warning(self, "Erreur", str(e))
