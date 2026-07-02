from PyQt6.QtWidgets import QWidget, QTreeWidget, QTreeWidgetItem, QVBoxLayout

class RoadmapWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        self.tree = QTreeWidget()
        self.tree.setHeaderLabel("Roadmap d'apprentissage")
        items = {
            "Java": ["POO", "Collections", "Exceptions", "Fichiers", "JDBC"],
            "Spring": ["Spring Core", "Spring Boot", "Spring MVC", "REST API", "Spring Data JPA", "Spring Security"],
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
            for s in sub:
                QTreeWidgetItem(cat_item, [s])
            self.tree.addTopLevelItem(cat_item)
        layout.addWidget(self.tree)
        self.setLayout(layout)
