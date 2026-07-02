from domain.interfaces import ConversationRepository, ProgressRepository, QuizRepository

class StatsService:
    def __init__(self, conv_repo: ConversationRepository, prog_repo: ProgressRepository, quiz_repo: QuizRepository):
        self.conv_repo = conv_repo
        self.prog_repo = prog_repo
        self.quiz_repo = quiz_repo

    def get_stats(self, user_id: int):
        convs = self.conv_repo.get_all_for_user(user_id)
        progress = self.prog_repo.get_for_user(user_id)
        quiz_results = self.quiz_repo.get_results_for_user(user_id)
        total_quiz = len(quiz_results)
        avg_score = sum(r.score for r in quiz_results) / total_quiz if total_quiz else 0
        modules_completed = sum(1 for p in progress if p.completed)
        return {
            "nb_conversations": len(convs),
            "nb_quiz": total_quiz,
            "score_moyen": round(avg_score, 2),
            "modules_termines": modules_completed
        }
