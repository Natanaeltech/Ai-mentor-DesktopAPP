from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QComboBox, QPushButton)
from domain.entities import Settings

class SettingsWidget(QWidget):
    def __init__(self, settings_repo, main_window):
        super().__init__()
        self.settings_repo = settings_repo
        self.main_window = main_window
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Modèle IA"))
        self.model_combo = QComboBox()
        self.model_combo.addItems(["qwen3", "qwen3-coder", "deepseek-coder", "gemma", "llama3"])
        layout.addWidget(self.model_combo)

        layout.addWidget(QLabel("Thème"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["clair", "sombre"])
        layout.addWidget(self.theme_combo)

        save_btn = QPushButton("Enregistrer")
        save_btn.clicked.connect(self.save_settings)
        layout.addWidget(save_btn)

        self.load_settings()
        self.setLayout(layout)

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
            if settings.theme == "sombre":
                self.main_window.setStyleSheet("background-color: #2b2b2b; color: #ffffff;")
            else:
                self.main_window.setStyleSheet("")
