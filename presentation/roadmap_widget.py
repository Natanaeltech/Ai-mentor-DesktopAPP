from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTreeWidget,
                             QTreeWidgetItem)

class RoadmapWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        # Titre
        title = QLabel("Roadmap d'apprentissage")
        title.setObjectName("heading")
        layout.addWidget(title)

        # Arbre
        self.tree = QTreeWidget()
        self.tree.setObjectName("roadmapTree")
        self.tree.setHeaderHidden(True)
        items = {
            "Java": ["POO", "Collections", "Exceptions", "Fichiers", "JDBC"],
            "Spring": ["Spring Core", "Spring Boot", "Spring MVC", "REST API",
                       "Spring Data JPA", "Spring Security"],
            "Docker": ["Docker", "Docker Compose"],
            "Linux": ["Linux", "Red Hat"],
            "Kubernetes": [],
            "AWS": [],
            "CI/CD": [],
            "API Security": ["JWT", "OAuth2", "OWASP"],
            "Architecture": ["Microservices", "Clean Code", "Design Patterns"],
            "Sécurité": ["OWASP Top 10", "OWASP API Security"]
        }
        for cat, sub in items.items():
            cat_item = QTreeWidgetItem([cat])
            font = cat_item.font(0)
            font.setBold(True)
            cat_item.setFont(0, font)
            for s in sub:
                QTreeWidgetItem(cat_item, [s])
            self.tree.addTopLevelItem(cat_item)
        self.tree.expandAll()
        layout.addWidget(self.tree)
