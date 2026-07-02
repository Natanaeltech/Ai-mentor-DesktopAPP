from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox
)
from PyQt6.QtCore import pyqtSignal, Qt
import qtawesome as qta

class RegisterWidget(QWidget):
    registered = pyqtSignal()

    def __init__(self, auth_service):
        super().__init__()
        self.auth_service = auth_service
        self.setObjectName("centralWidget")

        outer = QVBoxLayout(self)
        outer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = QWidget()
        card.setObjectName("authForm")
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(12)

        title = QLabel("Inscription")
        title.setObjectName("heading")
        card_layout.addWidget(title, alignment=Qt.AlignmentFlag.AlignCenter)

        sub = QLabel("Rejoignez AI Mentor Desktop")
        sub.setObjectName("subheading")
        card_layout.addWidget(sub, alignment=Qt.AlignmentFlag.AlignCenter)

        self.error_label = QLabel("")
        self.error_label.setObjectName("errorLabel")
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.error_label.setVisible(False)
        card_layout.addWidget(self.error_label)

        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Nom d'utilisateur")
        card_layout.addWidget(self.username_edit)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Email")
        card_layout.addWidget(self.email_edit)

        # Mot de passe avec action œil
        self.pw_edit = QLineEdit()
        self.pw_edit.setPlaceholderText("Mot de passe (min. 6 caractères)")
        self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.toggle_action = self.pw_edit.addAction(
            qta.icon('fa5s.eye', color='#64748B'),
            QLineEdit.ActionPosition.TrailingPosition
        )
        self.toggle_action.triggered.connect(self.toggle_password)
        card_layout.addWidget(self.pw_edit)

        self.confirm_edit = QLineEdit()
        self.confirm_edit.setPlaceholderText("Confirmer le mot de passe")
        self.confirm_edit.setEchoMode(QLineEdit.EchoMode.Password)
        card_layout.addWidget(self.confirm_edit)

        reg_btn = QPushButton("S'inscrire")
        reg_btn.clicked.connect(self.register)
        card_layout.addWidget(reg_btn)

        link_layout = QHBoxLayout()
        link_layout.addWidget(QLabel("Déjà un compte ?"))
        login_link = QLabel("Se connecter")
        login_link.setObjectName("link")
        login_link.setCursor(Qt.CursorShape.PointingHandCursor)
        login_link.mousePressEvent = lambda e: self.registered.emit()
        link_layout.addWidget(login_link)
        link_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addLayout(link_layout)

        outer.addWidget(card, alignment=Qt.AlignmentFlag.AlignCenter)

    def toggle_password(self):
        if self.pw_edit.echoMode() == QLineEdit.EchoMode.Password:
            self.pw_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_action.setIcon(qta.icon('fa5s.eye-slash', color='#64748B'))
        else:
            self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_action.setIcon(qta.icon('fa5s.eye', color='#64748B'))

    def register(self):
        username = self.username_edit.text().strip()
        email = self.email_edit.text().strip()
        password = self.pw_edit.text()
        confirm = self.confirm_edit.text()

        # Validations
        if not username:
            self.show_error("Le nom d'utilisateur est requis.")
            return
        if not email:
            self.show_error("L'email est requis.")
            return
        if not password:
            self.show_error("Le mot de passe est requis.")
            return
        if len(password) < 6:
            self.show_error("Le mot de passe doit contenir au moins 6 caractères.")
            return
        if password != confirm:
            self.show_error("Les mots de passe ne correspondent pas.")
            return

        try:
            self.auth_service.register(username, email, password)
            self.error_label.setVisible(False)
            QMessageBox.information(self, "Succès", "Compte créé. Vous pouvez vous connecter.")
            self.registered.emit()
        except Exception as e:
            self.show_error(str(e))

    def show_error(self, message):
        self.error_label.setText(message)
        self.error_label.setVisible(True)
