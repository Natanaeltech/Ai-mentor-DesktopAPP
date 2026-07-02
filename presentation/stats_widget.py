from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel

class StatsWidget(QWidget):
    def __init__(self, stats_service, main_window):
        super().__init__()
        self.stats_service = stats_service
        self.main_window = main_window
        layout = QVBoxLayout()
        self.label = QLabel()
        self.update_stats()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update_stats(self):
        if self.main_window.current_user:
            stats = self.stats_service.get_stats(self.main_window.current_user.id)
            text = (f"Conversations : {stats['nb_conversations']}\n"
                    f"Quiz réalisés : {stats['nb_quiz']}\n"
                    f"Score moyen : {stats['score_moyen']}\n"
                    f"Modules terminés : {stats['modules_termines']}")
            self.label.setText(text)
