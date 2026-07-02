from PyQt6.QtWidgets import (
    QWidget, QGridLayout, QVBoxLayout, QHBoxLayout, QLabel,
    QComboBox, QPushButton, QApplication, QFrame
)
from PyQt6.QtCore import Qt
from domain.entities import Settings

class SettingsWidget(QWidget):
    def __init__(self, settings_repo, main_window):
        super().__init__()
        self.settings_repo = settings_repo
        self.main_window = main_window
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.addWidget(QLabel("Paramètres"))

        card = QFrame()
        card.setObjectName("card")
        grid = QGridLayout(card)
        grid.setVerticalSpacing(16)
        grid.setHorizontalSpacing(12)
        grid.setContentsMargins(24, 24, 24, 24)

        grid.addWidget(QLabel("Modèle IA"), 0, 0)
        self.model_combo = QComboBox()
        self.model_combo.addItems(["qwen3", "qwen3-coder", "deepseek-coder", "gemma", "llama3"])
        grid.addWidget(self.model_combo, 0, 1)

        grid.addWidget(QLabel("Thème"), 1, 0)
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["clair", "sombre"])
        grid.addWidget(self.theme_combo, 1, 1)

        btn_layout = QHBoxLayout()
        save_btn = QPushButton("Enregistrer")
        save_btn.clicked.connect(self.save_settings)
        btn_layout.addWidget(save_btn)
        btn_layout.addStretch()
        grid.addLayout(btn_layout, 2, 0, 1, 2)

        main_layout.addWidget(card)
        main_layout.addStretch()
        self.load_settings()

    def load_settings(self):
        if self.main_window.current_user:
            settings = self.settings_repo.get_for_user(self.main_window.current_user.id)
            if settings:
                self.model_combo.setCurrentText(settings.model)
                self.theme_combo.setCurrentText(settings.theme)

    def save_settings(self):
        if self.main_window.current_user:
            settings = self.settings_repo.get_for_user(self.main_window.current_user.id)
            if not settings:
                settings = Settings(user_id=self.main_window.current_user.id)
            settings.model = self.model_combo.currentText()
            settings.theme = self.theme_combo.currentText()
            self.settings_repo.save(settings)
            qss_file = "resources/style_dark.qss" if settings.theme == "sombre" else "resources/style_light.qss"
            try:
                with open(qss_file, "r") as f:
                    QApplication.instance().setStyleSheet(f.read())
            except FileNotFoundError:
                pass
