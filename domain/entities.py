from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional

class Role(Enum):
    USER = "user"
    ASSISTANT = "assistant"

@dataclass
class User:
    id: Optional[int] = None
    username: str = ""
    email: str = ""
    password_hash: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    last_login: Optional[datetime] = None
    role: str = "user"
    active: bool = True

@dataclass
class Message:
    id: Optional[int] = None
    conversation_id: Optional[int] = None
    role: Role = Role.USER
    content: str = ""
    created_at: datetime = field(default_factory=datetime.now)

@dataclass
class Conversation:
    id: Optional[int] = None
    user_id: Optional[int] = None
    title: str = "Nouvelle conversation"
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    favorite: bool = False
    messages: List[Message] = field(default_factory=list)

@dataclass
class LoginHistory:
    id: Optional[int] = None
    user_id: int = 0
    login_time: Optional[datetime] = None
    logout_time: Optional[datetime] = None
    status: str = "success"
    ip: str = ""
    os: str = ""

@dataclass
class Progress:
    id: Optional[int] = None
    user_id: int = 0
    module: str = ""
    chapter: str = ""
    progress: float = 0.0
    completed: bool = False

@dataclass
class Quiz:
    id: Optional[int] = None
    module: str = ""
    question: str = ""
    answer: str = ""
    difficulty: str = "moyen"

@dataclass
class QuizResult:
    id: Optional[int] = None
    user_id: int = 0
    quiz_id: int = 0
    score: float = 0.0
    created_at: datetime = field(default_factory=datetime.now)

@dataclass
class Document:
    id: Optional[int] = None
    title: str = ""
    path: str = ""
    type: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    chunks: List[str] = field(default_factory=list)

@dataclass
class Settings:
    id: Optional[int] = None
    user_id: int = 0
    theme: str = "clair"
    language: str = "fr"
    model: str = "qwen3"
