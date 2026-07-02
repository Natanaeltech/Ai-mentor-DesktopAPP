from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QListWidget, QFileDialog,
                             QMessageBox, QInputDialog)
import qtawesome as qta

class DocumentsWidget(QWidget):
    def __init__(self, rag_service):
        super().__init__()
        self.rag_service = rag_service
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        # Titre
        title = QLabel("Documents")
        title.setObjectName("heading")
        layout.addWidget(title)

        # Liste des documents
        self.list_docs = QListWidget()
        self.list_docs.setObjectName("documentsList")
        self.refresh()
        layout.addWidget(self.list_docs)

        # Boutons
        btn_layout = QHBoxLayout()
        add_btn = QPushButton(" Ajouter")
        add_btn.setIcon(qta.icon('fa5s.plus', color='#CDD6F4'))
        add_btn.clicked.connect(self.add_document)
        btn_layout.addWidget(add_btn)

        del_btn = QPushButton(" Supprimer")
        del_btn.setIcon(qta.icon('fa5s.trash-alt', color='#CDD6F4'))
        del_btn.clicked.connect(self.delete_document)
        btn_layout.addWidget(del_btn)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

    def refresh(self):
        self.list_docs.clear()
        docs = self.rag_service.doc_repo.get_all()
        for d in docs:
            self.list_docs.addItem(d.title)

    def add_document(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Sélectionner un document", "",
            "Text/PDF/Markdown (*.txt *.md *.pdf)"
        )
        if path:
            title, ok = QInputDialog.getText(self, "Titre", "Titre du document :")
            if ok and title:
                self.rag_service.add_document(title, path)
                self.refresh()
                QMessageBox.information(self, "Succès", "Document ajouté. Redémarrez pour l'indexer.")

    def delete_document(self):
        current = self.list_docs.currentItem()
        if current:
            # Implémentation à compléter : suppression via le repository
            pass
