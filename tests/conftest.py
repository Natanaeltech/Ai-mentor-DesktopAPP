import pytest
from unittest.mock import AsyncMock, MagicMock
from infrastructure.repositories import (
    SqlUserRepository, SqlConversationRepository, SqlLoginHistoryRepository,
    SqlProgressRepository, SqlQuizRepository, SqlDocumentRepository, SqlSettingsRepository
)
from infrastructure.ollama_client import OllamaClient
from infrastructure.embedding_client import OllamaEmbeddingClient
from application.auth_service import AuthService
from application.chat_service import ChatService
from application.conversation_service import ConversationService
from application.quiz_service import QuizService
from application.rag_service import RagService
from application.stats_service import StatsService
from domain.entities import User, Conversation, Message, Role, Settings

@pytest.fixture
def mock_user_repo():
    return MagicMock(spec=SqlUserRepository)

@pytest.fixture
def mock_history_repo():
    return MagicMock(spec=SqlLoginHistoryRepository)

@pytest.fixture
def mock_settings_repo():
    return MagicMock(spec=SqlSettingsRepository)

@pytest.fixture
def mock_conv_repo():
    return MagicMock(spec=SqlConversationRepository)

@pytest.fixture
def mock_llm_client():
    client = MagicMock(spec=OllamaClient)
    client.generate_stream = AsyncMock()
    return client

@pytest.fixture
def mock_embedding_client():
    client = MagicMock(spec=OllamaEmbeddingClient)
    client.embed = AsyncMock()
    return client

@pytest.fixture
def mock_quiz_repo():
    return MagicMock(spec=SqlQuizRepository)

@pytest.fixture
def mock_doc_repo():
    return MagicMock(spec=SqlDocumentRepository)

@pytest.fixture
def mock_prog_repo():
    return MagicMock(spec=SqlProgressRepository)

@pytest.fixture
def auth_service(mock_user_repo, mock_history_repo, mock_settings_repo):
    return AuthService(mock_user_repo, mock_history_repo, mock_settings_repo)

@pytest.fixture
def chat_service(mock_llm_client, mock_conv_repo, mock_settings_repo):
    return ChatService(mock_llm_client, mock_conv_repo, mock_settings_repo)

@pytest.fixture
def conv_service(mock_conv_repo, mock_history_repo):
    return ConversationService(mock_conv_repo, mock_history_repo)

@pytest.fixture
def quiz_service(mock_llm_client, mock_quiz_repo, mock_settings_repo):
    return QuizService(mock_llm_client, mock_quiz_repo, mock_settings_repo)

@pytest.fixture
def rag_service(mock_doc_repo, mock_embedding_client):
    return RagService(mock_doc_repo, mock_embedding_client)

@pytest.fixture
def stats_service(mock_conv_repo, mock_prog_repo, mock_quiz_repo):
    return StatsService(mock_conv_repo, mock_prog_repo, mock_quiz_repo)
