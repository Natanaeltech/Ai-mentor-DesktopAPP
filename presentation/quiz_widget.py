import asyncio
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QComboBox, QTextEdit, QMessageBox)

class QuizWidget(QWidget):
    def __init__(self, quiz_service, main_window):
        super().__init__()
        self.quiz_service = quiz_service
        self.main_window = main_window
        self.current_quiz = None
        layout = QVBoxLayout()
        self.module_combo = QComboBox()
        self.module_combo.addItems(["Java", "Spring Boot", "Docker", "Linux", "Sécurité"])
        layout.addWidget(self.module_combo)
        gen_btn = QPushButton("Générer un quiz")
        gen_btn.clicked.connect(self.generate_quiz)
        layout.addWidget(gen_btn)

        self.question_label = QLabel("Question :")
        layout.addWidget(self.question_label)
        self.answer_edit = QTextEdit()
        layout.addWidget(self.answer_edit)
        submit_btn = QPushButton("Soumettre")
        submit_btn.clicked.connect(self.submit_answer)
        layout.addWidget(submit_btn)
        self.result_label = QLabel("")
        layout.addWidget(self.result_label)
        self.setLayout(layout)

    def generate_quiz(self):
        module = self.module_combo.currentText()
        loop = asyncio.get_event_loop()
        quiz = loop.run_until_complete(self.quiz_service.generate_quiz(module, "moyen", self.main_window.current_user.id))
        self.current_quiz = quiz
        self.question_label.setText(f"Question : {quiz.question}")

    def submit_answer(self):
        if not self.current_quiz:
            return
        user_answer = self.answer_edit.toPlainText()
        score = self.quiz_service.evaluate_answer(self.current_quiz, user_answer)
        self.quiz_service.save_result(self.main_window.current_user.id, self.current_quiz.id, score)
        self.result_label.setText(f"Score : {score}/1. Réponse correcte : {self.current_quiz.answer}")
