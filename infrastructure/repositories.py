from typing import List, Optional
from sqlalchemy.orm import Session
from domain.entities import User, Conversation, Message, Role, LoginHistory, Progress, Quiz, QuizResult, Document, Settings
from infrastructure.database import (
    SessionLocal, UserModel, ConversationModel, MessageModel, LoginHistoryModel,
    ProgressModel, QuizModel, QuizResultModel, DocumentModel, SettingsModel
)

def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class SqlUserRepository:
    def add(self, user: User) -> User:
        db = next(get_db())
        db_user = UserModel(username=user.username, email=user.email, password_hash=user.password_hash)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        user.id = db_user.id
        return user

    def get_by_email(self, email: str) -> Optional[User]:
        db = next(get_db())
        db_user = db.query(UserModel).filter(UserModel.email == email).first()
        if db_user:
            return User(id=db_user.id, username=db_user.username, email=db_user.email,
                        password_hash=db_user.password_hash, created_at=db_user.created_at)
        return None

    def get_by_id(self, user_id: int) -> Optional[User]:
        db = next(get_db())
        db_user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if db_user:
            return User(id=db_user.id, username=db_user.username, email=db_user.email,
                        password_hash=db_user.password_hash, created_at=db_user.created_at)
        return None

    def update(self, user: User) -> None:
        db = next(get_db())
        db.query(UserModel).filter(UserModel.id == user.id).update({
            "username": user.username,
            "email": user.email,
            "password_hash": user.password_hash,
            "updated_at": user.updated_at,
            "last_login": user.last_login,
            "active": user.active
        })
        db.commit()

    def delete(self, user_id: int) -> None:
        db = next(get_db())
        db.query(UserModel).filter(UserModel.id == user_id).delete()
        db.commit()

class SqlConversationRepository:
    def add(self, conv: Conversation) -> Conversation:
        db = next(get_db())
        db_conv = ConversationModel(user_id=conv.user_id, title=conv.title, favorite=conv.favorite)
        db.add(db_conv)
        db.commit()
        db.refresh(db_conv)
        conv.id = db_conv.id
        return conv

    def get_by_id(self, conv_id: int) -> Optional[Conversation]:
        db = next(get_db())
        db_conv = db.query(ConversationModel).filter(ConversationModel.id == conv_id).first()
        if db_conv:
            msgs = [Message(id=m.id, conversation_id=m.conversation_id, role=Role(m.role),
                            content=m.content, created_at=m.created_at) for m in db_conv.messages]
            return Conversation(id=db_conv.id, user_id=db_conv.user_id, title=db_conv.title,
                                created_at=db_conv.created_at, updated_at=db_conv.updated_at,
                                favorite=db_conv.favorite, messages=msgs)
        return None

    def get_all_for_user(self, user_id: int) -> List[Conversation]:
        db = next(get_db())
        db_convs = db.query(ConversationModel).filter(ConversationModel.user_id == user_id).all()
        return [Conversation(id=c.id, user_id=c.user_id, title=c.title, created_at=c.created_at,
                             updated_at=c.updated_at, favorite=c.favorite) for c in db_convs]

    def update(self, conv: Conversation) -> None:
        db = next(get_db())
        db.query(ConversationModel).filter(ConversationModel.id == conv.id).update({
            "title": conv.title, "favorite": conv.favorite, "updated_at": conv.updated_at
        })
        db.commit()

    def delete(self, conv_id: int) -> None:
        db = next(get_db())
        db.query(ConversationModel).filter(ConversationModel.id == conv_id).delete()
        db.commit()

    def add_message(self, message: Message) -> Message:
        db = next(get_db())
        db_msg = MessageModel(conversation_id=message.conversation_id, role=message.role.value, content=message.content)
        db.add(db_msg)
        db.commit()
        db.refresh(db_msg)
        message.id = db_msg.id
        return message

    def get_messages(self, conv_id: int) -> List[Message]:
        db = next(get_db())
        db_msgs = db.query(MessageModel).filter(MessageModel.conversation_id == conv_id).order_by(MessageModel.created_at).all()
        return [Message(id=m.id, conversation_id=m.conversation_id, role=Role(m.role), content=m.content) for m in db_msgs]

class SqlLoginHistoryRepository:
    def add(self, history: LoginHistory) -> None:
        db = next(get_db())
        db_hist = LoginHistoryModel(
            user_id=history.user_id,
            login_time=history.login_time,
            logout_time=history.logout_time,
            status=history.status,
            ip=history.ip,
            os=history.os
        )
        db.add(db_hist)
        db.commit()

    def get_all_for_user(self, user_id: int) -> List[LoginHistory]:
        db = next(get_db())
        rows = db.query(LoginHistoryModel).filter(LoginHistoryModel.user_id == user_id).all()
        return [LoginHistory(id=r.id, user_id=r.user_id, login_time=r.login_time,
                             logout_time=r.logout_time, status=r.status, ip=r.ip, os=r.os) for r in rows]

class SqlProgressRepository:
    def update_progress(self, progress: Progress) -> None:
        db = next(get_db())
        existing = db.query(ProgressModel).filter(
            ProgressModel.user_id == progress.user_id,
            ProgressModel.module == progress.module,
            ProgressModel.chapter == progress.chapter
        ).first()
        if existing:
            existing.progress = progress.progress
            existing.completed = progress.completed
        else:
            db.add(ProgressModel(
                user_id=progress.user_id, module=progress.module,
                chapter=progress.chapter, progress=progress.progress, completed=progress.completed
            ))
        db.commit()

    def get_for_user(self, user_id: int) -> List[Progress]:
        db = next(get_db())
        rows = db.query(ProgressModel).filter(ProgressModel.user_id == user_id).all()
        return [Progress(id=r.id, user_id=r.user_id, module=r.module, chapter=r.chapter,
                         progress=r.progress, completed=r.completed) for r in rows]

class SqlQuizRepository:
    def add_quiz(self, quiz: Quiz) -> Quiz:
        db = next(get_db())
        db_q = QuizModel(module=quiz.module, question=quiz.question, answer=quiz.answer, difficulty=quiz.difficulty)
        db.add(db_q)
        db.commit()
        db.refresh(db_q)
        quiz.id = db_q.id
        return quiz

    def get_by_module(self, module: str) -> List[Quiz]:
        db = next(get_db())
        rows = db.query(QuizModel).filter(QuizModel.module == module).all()
        return [Quiz(id=r.id, module=r.module, question=r.question, answer=r.answer, difficulty=r.difficulty) for r in rows]

    def add_result(self, result: QuizResult) -> None:
        db = next(get_db())
        db_r = QuizResultModel(user_id=result.user_id, quiz_id=result.quiz_id, score=result.score)
        db.add(db_r)
        db.commit()

    def get_results_for_user(self, user_id: int) -> List[QuizResult]:
        db = next(get_db())
        rows = db.query(QuizResultModel).filter(QuizResultModel.user_id == user_id).all()
        return [QuizResult(id=r.id, user_id=r.user_id, quiz_id=r.quiz_id, score=r.score) for r in rows]

class SqlDocumentRepository:
    def add(self, doc: Document) -> Document:
        db = next(get_db())
        db_doc = DocumentModel(title=doc.title, path=doc.path, type=doc.type)
        db.add(db_doc)
        db.commit()
        db.refresh(db_doc)
        doc.id = db_doc.id
        return doc

    def get_all(self) -> List[Document]:
        db = next(get_db())
        rows = db.query(DocumentModel).all()
        return [Document(id=r.id, title=r.title, path=r.path, type=r.type) for r in rows]

    def delete(self, doc_id: int) -> None:
        db = next(get_db())
        db.query(DocumentModel).filter(DocumentModel.id == doc_id).delete()
        db.commit()

class SqlSettingsRepository:
    def get_for_user(self, user_id: int) -> Optional[Settings]:
        db = next(get_db())
        row = db.query(SettingsModel).filter(SettingsModel.user_id == user_id).first()
        if row:
            return Settings(id=row.id, user_id=row.user_id, theme=row.theme,
                            language=row.language, model=row.model)
        return None

    def save(self, settings: Settings) -> None:
        db = next(get_db())
        existing = db.query(SettingsModel).filter(SettingsModel.user_id == settings.user_id).first()
        if existing:
            existing.theme = settings.theme
            existing.language = settings.language
            existing.model = settings.model
        else:
            db.add(SettingsModel(user_id=settings.user_id, theme=settings.theme,
                                 language=settings.language, model=settings.model))
        db.commit()
