from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QListWidget, QFileDialog, QMessageBox, QInputDialog)

class DocumentsWidget(QWidget):
    def __init__(self, rag_service):
        super().__init__()
        self.rag_service = rag_service
        layout = QVBoxLayout()
        self.list_docs = QListWidget()
        self.refresh()
        layout.addWidget(self.list_docs)

        btn_layout = QHBoxLayout()
        add_btn = QPushButton("Ajouter un document")
        add_btn.clicked.connect(self.add_document)
        del_btn = QPushButton("Supprimer")
        del_btn.clicked.connect(self.delete_document)
        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(del_btn)
        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def refresh(self):
        self.list_docs.clear()
        docs = self.rag_service.doc_repo.get_all()
        for d in docs:
            self.list_docs.addItem(d.title)

    def add_document(self):
        path, _ = QFileDialog.getOpenFileName(self, "Sélectionner un document", "", "Text/PDF/Markdown (*.txt *.md *.pdf)")
        if path:
            title, ok = QInputDialog.getText(self, "Titre", "Titre du document :")
            if ok and title:
                self.rag_service.add_document(title, path)
                self.refresh()
                QMessageBox.information(self, "Succès", "Document ajouté. Redémarrez pour l'indexer.")

    def delete_document(self):
        pass
