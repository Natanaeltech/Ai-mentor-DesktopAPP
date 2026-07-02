import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'ai_mentor.db')}"
OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3"
EMBEDDING_MODEL = "nomic-embed-text"
