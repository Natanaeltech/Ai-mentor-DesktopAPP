from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget,
    QListWidget, QListWidgetItem, QPushButton, QFrame
)
from PyQt6.QtCore import Qt, QSize
import qtawesome as qta
from presentation.login_widget import LoginWidget
from presentation.register_widget import RegisterWidget
from presentation.chat_widget import ChatWidget
from presentation.history_widget import HistoryWidget
from presentation.roadmap_widget import RoadmapWidget
from presentation.quiz_widget import QuizWidget
from presentation.documents_widget import DocumentsWidget
from presentation.stats_widget import StatsWidget
from presentation.settings_widget import SettingsWidget
from application.auth_service import AuthService
from application.chat_service import ChatService
from application.conversation_service import ConversationService
from application.quiz_service import QuizService
from application.rag_service import RagService
from application.stats_service import StatsService
from infrastructure.repositories import (
    SqlUserRepository, SqlConversationRepository, SqlLoginHistoryRepository,
    SqlProgressRepository, SqlQuizRepository, SqlDocumentRepository, SqlSettingsRepository
)
from infrastructure.ollama_client import OllamaClient
from infrastructure.embedding_client import OllamaEmbeddingClient

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Mentor Desktop")
        self.resize(1100, 750)

        self.user_repo = SqlUserRepository()
        self.conv_repo = SqlConversationRepository()
        self.history_repo = SqlLoginHistoryRepository()
        self.settings_repo = SqlSettingsRepository()
        self.prog_repo = SqlProgressRepository()
        self.quiz_repo = SqlQuizRepository()
        self.doc_repo = SqlDocumentRepository()

        self.llm_client = OllamaClient()
        self.embedding_client = OllamaEmbeddingClient()

        self.auth_service = AuthService(self.user_repo, self.history_repo, self.settings_repo)
        self.chat_service = ChatService(self.llm_client, self.conv_repo, self.settings_repo)
        self.conv_service = ConversationService(self.conv_repo, self.history_repo)
        self.quiz_service = QuizService(self.llm_client, self.quiz_repo, self.settings_repo)
        self.rag_service = RagService(self.doc_repo, self.embedding_client)
        self.stats_service = StatsService(self.conv_repo, self.prog_repo, self.quiz_repo)

        self.current_user = None
        self.init_ui()

    def init_ui(self):
        self.central_stack = QStackedWidget()
        self.setCentralWidget(self.central_stack)

        self.login_widget = LoginWidget(self.auth_service)
        self.login_widget.login_success.connect(self.on_login_success)
        self.login_widget.register_request.connect(self.show_register)
        self.central_stack.addWidget(self.login_widget)

        self.register_widget = RegisterWidget(self.auth_service)
        self.register_widget.registered.connect(self.show_login)
        self.central_stack.addWidget(self.register_widget)

        # ---------- Interface principale ----------
        self.main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ---------- Sidebar ----------
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(200)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)

        self.nav_list = QListWidget()
        self.nav_list.setObjectName("navList")
        self.nav_list.setIconSize(QSize(20, 20))

        nav_items = [
            ("Chat", "fa5s.comments"),
            ("Historique", "fa5s.history"),
            ("Roadmap", "fa5s.route"),
            ("Quiz", "fa5s.question-circle"),
            ("Documents", "fa5s.folder-open"),
            ("Statistiques", "fa5s.chart-bar"),
            ("Paramètres", "fa5s.cog")
        ]

        for text, icon_name in nav_items:
            item = QListWidgetItem()
            item.setIcon(qta.icon(icon_name, color='#A6ADC8'))
            item.setText(text)
            self.nav_list.addItem(item)

        self.nav_list.currentRowChanged.connect(self.switch_page)
        sidebar_layout.addWidget(self.nav_list, 1)

        separator = QFrame()
        separator.setObjectName("sidebarSeparator")
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setFixedHeight(2)
        sidebar_layout.addWidget(separator)

        logout_btn = QPushButton(" Déconnexion")
        logout_btn.setIcon(qta.icon('fa5s.sign-out-alt', color='#F38BA8'))
        logout_btn.setObjectName("logoutButton")
        logout_btn.clicked.connect(self.logout)
        sidebar_layout.addWidget(logout_btn)

        main_layout.addWidget(sidebar)

        # ---------- Pages ----------
        self.pages_stack = QStackedWidget()
        self.pages_stack.setObjectName("pagesStack")
        self.chat_page = ChatWidget(self.chat_service, self)
        self.history_page = HistoryWidget(self.conv_service, self.chat_service, self)
        self.roadmap_page = RoadmapWidget()
        self.quiz_page = QuizWidget(self.quiz_service, self)
        self.documents_page = DocumentsWidget(self.rag_service)
        self.stats_page = StatsWidget(self.stats_service, self)
        self.settings_page = SettingsWidget(self.settings_repo, self)

        self.pages_stack.addWidget(self.chat_page)
        self.pages_stack.addWidget(self.history_page)
        self.pages_stack.addWidget(self.roadmap_page)
        self.pages_stack.addWidget(self.quiz_page)
        self.pages_stack.addWidget(self.documents_page)
        self.pages_stack.addWidget(self.stats_page)
        self.pages_stack.addWidget(self.settings_page)

        main_layout.addWidget(self.pages_stack, 1)
        self.main_widget.setLayout(main_layout)
        self.central_stack.addWidget(self.main_widget)

        self.central_stack.setCurrentWidget(self.login_widget)

    def switch_page(self, index):
        self.pages_stack.setCurrentIndex(index)

    def on_login_success(self, user):
        self.current_user = user
        self.chat_service.create_conversation(user.id)
        self.central_stack.setCurrentWidget(self.main_widget)

    def show_register(self):
        self.central_stack.setCurrentWidget(self.register_widget)

    def show_login(self):
        self.central_stack.setCurrentWidget(self.login_widget)

    def logout(self):
        self.current_user = None
        self.central_stack.setCurrentWidget(self.login_widget)
