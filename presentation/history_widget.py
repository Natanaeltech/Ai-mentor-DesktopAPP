from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QListWidget,
                             QPushButton, QLabel)

class HistoryWidget(QWidget):
    def __init__(self, conv_service, chat_service, main_window):
        super().__init__()
        self.conv_service = conv_service
        self.chat_service = chat_service
        self.main_window = main_window
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        # Titre Conversations
        conv_title = QLabel("Conversations")
        conv_title.setObjectName("heading")
        layout.addWidget(conv_title)

        self.list_conv = QListWidget()
        self.list_conv.setObjectName("historyList")
        self.refresh_conversations()
        layout.addWidget(self.list_conv)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(QPushButton("Ouvrir"))
        btn_layout.addWidget(QPushButton("Renommer"))
        btn_layout.addWidget(QPushButton("Favori"))
        btn_layout.addWidget(QPushButton("Supprimer"))
        layout.addLayout(btn_layout)

        # Titre Historique de connexions
        login_title = QLabel("Historique de connexions")
        login_title.setObjectName("heading")
        layout.addWidget(login_title)

        self.history_list = QListWidget()
        self.history_list.setObjectName("loginHistoryList")
        self.refresh_login_history()
        layout.addWidget(self.history_list)

    def refresh_conversations(self):
        self.list_conv.clear()
        if self.main_window.current_user:
            convs = self.conv_service.get_user_conversations(self.main_window.current_user.id)
            for c in convs:
                fav = "★ " if c.favorite else ""
                self.list_conv.addItem(f"{fav}{c.title}")

    def refresh_login_history(self):
        self.history_list.clear()
        if self.main_window.current_user:
            logs = self.conv_service.get_login_history(self.main_window.current_user.id)
            for l in logs:
                self.history_list.addItem(f"{l.login_time} - {l.status}")
