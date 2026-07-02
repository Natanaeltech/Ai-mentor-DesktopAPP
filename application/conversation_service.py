from typing import List
from domain.interfaces import ConversationRepository, LoginHistoryRepository
from domain.entities import Conversation, LoginHistory

class ConversationService:
    def __init__(self, conv_repo: ConversationRepository, history_repo: LoginHistoryRepository):
        self.conv_repo = conv_repo
        self.history_repo = history_repo

    def get_user_conversations(self, user_id: int) -> List[Conversation]:
        return self.conv_repo.get_all_for_user(user_id)

    def rename(self, conv_id: int, title: str):
        conv = self.conv_repo.get_by_id(conv_id)
        if conv:
            conv.title = title
            self.conv_repo.update(conv)

    def toggle_favorite(self, conv_id: int):
        conv = self.conv_repo.get_by_id(conv_id)
        if conv:
            conv.favorite = not conv.favorite
            self.conv_repo.update(conv)

    def delete(self, conv_id: int):
        self.conv_repo.delete(conv_id)

    def get_login_history(self, user_id: int) -> List[LoginHistory]:
        return self.history_repo.get_all_for_user(user_id)
