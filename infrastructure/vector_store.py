import numpy as np
from typing import List, Tuple

class VectorStore:
    def __init__(self):
        self.chunks = []
        self.embeddings = []
        self.metadata = []

    def add(self, chunks: List[str], embeddings: List[List[float]], metadata: List[dict]):
        self.chunks.extend(chunks)
        self.embeddings.extend(embeddings)
        self.metadata.extend(metadata)

    def search(self, query_embedding: List[float], top_k: int = 3) -> List[Tuple[str, float, dict]]:
        if not self.embeddings:
            return []
        query_vec = np.array(query_embedding)
        scores = []
        for i, emb in enumerate(self.embeddings):
            vec = np.array(emb)
            sim = np.dot(query_vec, vec) / (np.linalg.norm(query_vec) * np.linalg.norm(vec) + 1e-8)
            scores.append((i, sim))
        scores.sort(key=lambda x: x[1], reverse=True)
        top = scores[:top_k]
        return [(self.chunks[i], s, self.metadata[i]) for i, s in top]

    def clear(self):
        self.chunks = []
        self.embeddings = []
        self.metadata = []
