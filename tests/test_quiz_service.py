import pytest
from domain.entities import Quiz, Settings

def __aiter_chunks(chunks):
    async def gen():
        for c in chunks:
            yield c
    return gen()

@pytest.mark.asyncio
async def test_generate_quiz(quiz_service, mock_llm_client, mock_quiz_repo, mock_settings_repo):
    mock_settings_repo.get_for_user.return_value = Settings(model="qwen3")
    mock_llm_client.generate_stream.return_value = __aiter_chunks(['{"question": "Quelle est la capitale?", "answer": "Paris"}'])
    mock_quiz_repo.add_quiz.side_effect = lambda q: setattr(q, 'id', 1) or q

    quiz = await quiz_service.generate_quiz("Java", "moyen", 1)
    assert quiz.question == "Quelle est la capitale?"
    assert quiz.answer == "Paris"
    mock_quiz_repo.add_quiz.assert_called_once()

def test_evaluate_answer_exact_match(quiz_service):
    quiz = Quiz(module="Java", question="?", answer="Paris")
    score = quiz_service.evaluate_answer(quiz, "Paris")
    assert score == 1.0

def test_evaluate_answer_wrong(quiz_service):
    quiz = Quiz(module="Java", question="?", answer="Paris")
    score = quiz_service.evaluate_answer(quiz, "Londres")
    assert score == 0.0

def test_save_result(quiz_service, mock_quiz_repo):
    quiz_service.save_result(1, 1, 0.8)
    mock_quiz_repo.add_result.assert_called_once()
