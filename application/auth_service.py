import bcrypt
from datetime import datetime
from domain.entities import User
from domain.interfaces import UserRepository, LoginHistoryRepository, LoginHistory, SettingsRepository, Settings
from config import DEFAULT_MODEL

class AuthService:
    def __init__(self, user_repo: UserRepository, history_repo: LoginHistoryRepository, settings_repo: SettingsRepository):
        self.user_repo = user_repo
        self.history_repo = history_repo
        self.settings_repo = settings_repo

    def register(self, username: str, email: str, password: str) -> User:
        existing = self.user_repo.get_by_email(email)
        if existing:
            raise ValueError("Cet email est déjà utilisé.")
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        user = User(username=username, email=email, password_hash=hashed)
        user = self.user_repo.add(user)
        default_settings = Settings(user_id=user.id, theme="clair", language="fr", model=DEFAULT_MODEL)
        self.settings_repo.save(default_settings)
        return user

    def login(self, email: str, password: str) -> User:
        user = self.user_repo.get_by_email(email)
        if not user:
            raise ValueError("Email ou mot de passe incorrect.")
        if not bcrypt.checkpw(password.encode('utf-8'), user.password_hash.encode('utf-8')):
            self.history_repo.add(LoginHistory(user_id=user.id, login_time=datetime.now(), status="failed", os=""))
            raise ValueError("Email ou mot de passe incorrect.")
        self.history_repo.add(LoginHistory(user_id=user.id, login_time=datetime.now(), status="success", os=""))
        return user

    def change_password(self, user_id: int, old_pw: str, new_pw: str):
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise ValueError("Utilisateur introuvable.")
        if not bcrypt.checkpw(old_pw.encode(), user.password_hash.encode()):
            raise ValueError("Ancien mot de passe incorrect.")
        user.password_hash = bcrypt.hashpw(new_pw.encode(), bcrypt.gensalt()).decode()
        self.user_repo.update(user)

    def delete_account(self, user_id: int):
        self.user_repo.delete(user_id)
