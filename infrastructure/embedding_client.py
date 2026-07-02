import httpx
from typing import List
from domain.interfaces import EmbeddingClient
from config import OLLAMA_BASE_URL, EMBEDDING_MODEL

class OllamaEmbeddingClient(EmbeddingClient):
    async def embed(self, texts: List[str]) -> List[List[float]]:
        url = f"{OLLAMA_BASE_URL}/api/embeddings"
        embeddings = []
        async with httpx.AsyncClient() as client:
            for text in texts:
                resp = await client.post(url, json={"model": EMBEDDING_MODEL, "prompt": text})
                if resp.status_code == 200:
                    data = resp.json()
                    embeddings.append(data["embedding"])
                else:
                    embeddings.append([])
        return embeddings
