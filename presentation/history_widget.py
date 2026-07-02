from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QListWidget,
                             QPushButton, QInputDialog, QMessageBox, QLabel)

class HistoryWidget(QWidget):
    def __init__(self, conv_service, chat_service, main_window):
        super().__init__()
        self.conv_service = conv_service
        self.chat_service = chat_service
        self.main_window = main_window
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Conversations"))
        self.list_conv = QListWidget()
        self.refresh_conversations()
        layout.addWidget(self.list_conv)

        btn_layout = QHBoxLayout()
        open_btn = QPushButton("Ouvrir")
        open_btn.clicked.connect(self.open_selected)
        rename_btn = QPushButton("Renommer")
        rename_btn.clicked.connect(self.rename_selected)
        fav_btn = QPushButton("Favori")
        fav_btn.clicked.connect(self.toggle_fav)
        del_btn = QPushButton("Supprimer")
        del_btn.clicked.connect(self.delete_selected)
        btn_layout.addWidget(open_btn)
        btn_layout.addWidget(rename_btn)
        btn_layout.addWidget(fav_btn)
        btn_layout.addWidget(del_btn)
        layout.addLayout(btn_layout)

        layout.addWidget(QLabel("Historique de connexions"))
        self.history_list = QListWidget()
        self.refresh_login_history()
        layout.addWidget(self.history_list)
        self.setLayout(layout)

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

    def open_selected(self):
        pass  # simplifié

    def rename_selected(self):
        item = self.list_conv.currentItem()
        if item:
            new_name, ok = QInputDialog.getText(self, "Renommer", "Nouveau titre :")
            if ok and new_name:
                pass

    def toggle_fav(self):
        pass

    def delete_selected(self):
        pass
