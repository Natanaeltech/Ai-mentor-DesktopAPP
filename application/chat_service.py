from typing import AsyncGenerator, List
from datetime import datetime
from domain.interfaces import LlmClient, ConversationRepository, SettingsRepository
from domain.entities import Conversation, Message, Role

SYSTEM_PROMPT = (
    "Tu es AI Mentor. "
    "Tu es un ingénieur logiciel senior, architecte logiciel, expert Java, Spring Boot, "
    "Spring Security, API REST, API Security, Docker, Kubernetes, Linux, Red Hat, AWS, "
    "PostgreSQL, réseaux TCP/IP et cybersécurité. "
    "Tu enseignes progressivement du débutant à l'expert. "
    "Chaque réponse doit contenir une explication simple, une explication avancée, "
    "des exemples de code complets, les bonnes pratiques, les erreurs fréquentes, "
    "avantages/inconvénients, questions d'entretien, un exercice et sa correction. "
    "Tu adaptes ton niveau à l'utilisateur."
)

class ChatService:
    def __init__(self, llm_client: LlmClient, conv_repo: ConversationRepository, settings_repo: SettingsRepository):
        self.llm = llm_client
        self.conv_repo = conv_repo
        self.settings_repo = settings_repo
        self.current_conv: Conversation = None

    def load_conversation(self, conv: Conversation):
        self.current_conv = conv
        if not conv.messages:
            conv.messages = self.conv_repo.get_messages(conv.id)

    def create_conversation(self, user_id: int, title: str = "Nouvelle conversation") -> Conversation:
        conv = Conversation(user_id=user_id, title=title)
        conv = self.conv_repo.add(conv)
        self.current_conv = conv
        return conv

    async def send_message(self, user_text: str) -> AsyncGenerator[str, None]:
        if not self.current_conv:
            raise Exception("Aucune conversation active.")
        user_msg = Message(conversation_id=self.current_conv.id, role=Role.USER, content=user_text)
        self.conv_repo.add_message(user_msg)
        self.current_conv.messages.append(user_msg)

        settings = self.settings_repo.get_for_user(self.current_conv.user_id)
        model = settings.model if settings else "qwen3"

        prompt = SYSTEM_PROMPT + "\n\n"
        for msg in self.current_conv.messages:
            if msg.role == Role.USER:
                prompt += f"User: {msg.content}\n"
            else:
                prompt += f"Assistant: {msg.content}\n"
        prompt += "Assistant: "

        assistant_content = ""
        async for chunk in self.llm.generate_stream(model, prompt):
            assistant_content += chunk
            yield chunk
        asst_msg = Message(conversation_id=self.current_conv.id, role=Role.ASSISTANT, content=assistant_content)
        self.conv_repo.add_message(asst_msg)
        self.current_conv.messages.append(asst_msg)
        self.current_conv.updated_at = datetime.now()
        self.conv_repo.update(self.current_conv)

    async def regenerate_last(self) -> AsyncGenerator[str, None]:
        if self.current_conv and self.current_conv.messages:
            if self.current_conv.messages[-1].role == Role.ASSISTANT:
                last = self.current_conv.messages.pop()
                last_user = None
                for m in reversed(self.current_conv.messages):
                    if m.role == Role.USER:
                        last_user = m
                        break
                if last_user:
                    self.current_conv.messages = [m for m in self.current_conv.messages if m != last_user]
                    async for chunk in self.send_message(last_user.content):
                        yield chunk
                    return
        return
        yield
