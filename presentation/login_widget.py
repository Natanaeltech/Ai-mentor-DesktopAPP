from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton
)
from PyQt6.QtCore import pyqtSignal, Qt
import qtawesome as qta

class LoginWidget(QWidget):
    login_success = pyqtSignal(object)
    register_request = pyqtSignal()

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

        title = QLabel("Connexion")
        title.setObjectName("heading")
        card_layout.addWidget(title, alignment=Qt.AlignmentFlag.AlignCenter)

        sub = QLabel("Accédez à votre mentor IA")
        sub.setObjectName("subheading")
        card_layout.addWidget(sub, alignment=Qt.AlignmentFlag.AlignCenter)

        self.error_label = QLabel("")
        self.error_label.setObjectName("errorLabel")
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.error_label.setVisible(False)
        card_layout.addWidget(self.error_label)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Email")
        card_layout.addWidget(self.email_edit)

        # Mot de passe avec action œil (icône dans le champ)
        self.pw_edit = QLineEdit()
        self.pw_edit.setPlaceholderText("Mot de passe")
        self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.toggle_action = self.pw_edit.addAction(
            qta.icon('fa5s.eye', color='#A6ADC8'),
            QLineEdit.ActionPosition.TrailingPosition
        )
        self.toggle_action.triggered.connect(self.toggle_password)
        card_layout.addWidget(self.pw_edit)

        login_btn = QPushButton("Se connecter")
        login_btn.clicked.connect(self.login)
        card_layout.addWidget(login_btn)

        link_layout = QHBoxLayout()
        link_layout.addWidget(QLabel("Pas encore de compte ?"))
        reg_link = QLabel("Créer un compte")
        reg_link.setObjectName("link")
        reg_link.setCursor(Qt.CursorShape.PointingHandCursor)
        reg_link.mousePressEvent = lambda e: self.register_request.emit()
        link_layout.addWidget(reg_link)
        link_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addLayout(link_layout)

        outer.addWidget(card, alignment=Qt.AlignmentFlag.AlignCenter)

    def toggle_password(self):
        if self.pw_edit.echoMode() == QLineEdit.EchoMode.Password:
            self.pw_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_action.setIcon(qta.icon('fa5s.eye-slash', color='#A6ADC8'))
        else:
            self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_action.setIcon(qta.icon('fa5s.eye', color='#A6ADC8'))

    def login(self):
        email = self.email_edit.text().strip()
        password = self.pw_edit.text()
        # Validation des champs vides
        if not email:
            self.show_error("Veuillez saisir votre email.")
            return
        if not password:
            self.show_error("Veuillez saisir votre mot de passe.")
            return
        try:
            user = self.auth_service.login(email, password)
            self.error_label.setVisible(False)
            self.login_success.emit(user)
        except Exception as e:
            self.show_error(str(e))

    def show_error(self, message):
        self.error_label.setText(message)
        self.error_label.setVisible(True)
