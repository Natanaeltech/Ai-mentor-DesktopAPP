from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from config import DATABASE_URL

Base = declarative_base()

class UserModel(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    last_login = Column(DateTime, nullable=True)
    role = Column(String, default='user')
    active = Column(Boolean, default=True)

class ConversationModel(Base):
    __tablename__ = 'conversations'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    title = Column(String)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    favorite = Column(Boolean, default=False)
    messages = relationship("MessageModel", back_populates="conversation", cascade="all, delete-orphan")

class MessageModel(Base):
    __tablename__ = 'messages'
    id = Column(Integer, primary_key=True)
    conversation_id = Column(Integer, ForeignKey('conversations.id'))
    role = Column(String)
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    conversation = relationship("ConversationModel", back_populates="messages")

class LoginHistoryModel(Base):
    __tablename__ = 'login_history'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    login_time = Column(DateTime)
    logout_time = Column(DateTime, nullable=True)
    status = Column(String)
    ip = Column(String)
    os = Column(String)

class ProgressModel(Base):
    __tablename__ = 'progress'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    module = Column(String)
    chapter = Column(String)
    progress = Column(Float, default=0.0)
    completed = Column(Boolean, default=False)

class QuizModel(Base):
    __tablename__ = 'quiz'
    id = Column(Integer, primary_key=True)
    module = Column(String)
    question = Column(Text)
    answer = Column(Text)
    difficulty = Column(String)

class QuizResultModel(Base):
    __tablename__ = 'quiz_results'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    quiz_id = Column(Integer, ForeignKey('quiz.id'))
    score = Column(Float)
    created_at = Column(DateTime, default=datetime.now)

class DocumentModel(Base):
    __tablename__ = 'documents'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    path = Column(String)
    type = Column(String)
    created_at = Column(DateTime, default=datetime.now)

class SettingsModel(Base):
    __tablename__ = 'settings'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), unique=True)
    theme = Column(String, default='clair')
    language = Column(String, default='fr')
    model = Column(String, default='qwen3')

engine = create_engine(DATABASE_URL, echo=False)
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)
