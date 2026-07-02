import json, re
from domain.interfaces import LlmClient, QuizRepository, SettingsRepository
from domain.entities import Quiz, QuizResult

class QuizService:
    def __init__(self, llm: LlmClient, quiz_repo: QuizRepository, settings_repo: SettingsRepository):
        self.llm = llm
        self.quiz_repo = quiz_repo
        self.settings_repo = settings_repo

    async def generate_quiz(self, module: str, difficulty: str, user_id: int) -> Quiz:
        settings = self.settings_repo.get_for_user(user_id)
        model = settings.model if settings else "qwen3"
        prompt = (
            f"Génère un quiz sur le module '{module}' avec une difficulté '{difficulty}'. "
            "Retourne un objet JSON avec les clés 'question' et 'answer'. "
            "La question doit être technique et pertinente. La réponse doit être précise."
        )
        full_response = ""
        async for chunk in self.llm.generate_stream(model, prompt):
            full_response += chunk
        try:
            json_match = re.search(r'\{.*\}', full_response, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                quiz = Quiz(module=module, question=data["question"], answer=data["answer"], difficulty=difficulty)
                quiz = self.quiz_repo.add_quiz(quiz)
                return quiz
        except:
            pass
        quiz = Quiz(module=module, question="Question par défaut", answer="Réponse", difficulty=difficulty)
        return self.quiz_repo.add_quiz(quiz)

    def evaluate_answer(self, quiz: Quiz, user_answer: str) -> float:
        return 1.0 if user_answer.strip().lower() == quiz.answer.strip().lower() else 0.0

    def save_result(self, user_id: int, quiz_id: int, score: float):
        self.quiz_repo.add_result(QuizResult(user_id=user_id, quiz_id=quiz_id, score=score))

    def get_quizzes(self, module: str) -> list:
        return self.quiz_repo.get_by_module(module)

    def get_user_results(self, user_id: int) -> list:
        return self.quiz_repo.get_results_for_user(user_id)
