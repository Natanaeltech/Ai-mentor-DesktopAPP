import httpx
from typing import AsyncGenerator, Optional
from domain.interfaces import LlmClient
from config import OLLAMA_BASE_URL

class OllamaClient(LlmClient):
    def __init__(self):
        self.base_url = OLLAMA_BASE_URL

    async def generate_stream(self, model: str, prompt: str, context: Optional[list] = None) -> AsyncGenerator[str, None]:
        url = f"{self.base_url}/api/generate"
        payload = {"model": model, "prompt": prompt, "stream": True}
        if context:
            payload["context"] = context
        async with httpx.AsyncClient() as client:
            async with client.stream("POST", url, json=payload, timeout=120) as response:
                async for line in response.aiter_lines():
                    if line.strip():
                        try:
                            data = httpx.json.loads(line)
                            if "response" in data:
                                yield data["response"]
                            if data.get("done"):
                                break
                        except:
                            continue
