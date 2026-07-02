import os
from domain.entities import Document
from infrastructure.vector_store import VectorStore
from infrastructure.embedding_client import OllamaEmbeddingClient
from infrastructure.repositories import SqlDocumentRepository

class RagService:
    def __init__(self, doc_repo: SqlDocumentRepository, embedding_client: OllamaEmbeddingClient):
        self.doc_repo = doc_repo
        self.embedding_client = embedding_client
        self.vector_store = VectorStore()
        self._initialized = False

    async def load_documents(self):
        docs = self.doc_repo.get_all()
        for doc in docs:
            if not os.path.exists(doc.path):
                continue
            with open(doc.path, 'r', encoding='utf-8') as f:
                content = f.read()
            chunks = [content[i:i+500] for i in range(0, len(content), 500)]
            embeddings = await self.embedding_client.embed(chunks)
            meta = [{"doc_id": doc.id, "chunk_idx": i} for i in range(len(chunks))]
            self.vector_store.add(chunks, embeddings, meta)
        self._initialized = True

    async def search_context(self, query: str, top_k: int = 3) -> str:
        if not self._initialized:
            await self.load_documents()
        emb = await self.embedding_client.embed([query])
        results = self.vector_store.search(emb[0], top_k)
        context = "\n\n".join([f"Contexte issu de {r[2]['doc_id']}: {r[0]}" for r in results])
        return context

    def add_document(self, title: str, filepath: str) -> Document:
        doc = Document(title=title, path=filepath, type=os.path.splitext(filepath)[1])
        doc = self.doc_repo.add(doc)
        self._initialized = False
        return doc
