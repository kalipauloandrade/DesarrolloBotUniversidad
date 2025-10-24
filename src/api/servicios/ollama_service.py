import os
import asyncio
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

class OllamaService:
    def __init__(self, model_name=None, base_url=None):
        self.model = model_name or os.getenv("OLLAMA_MODEL", "phi3")
        self.base_url = base_url or os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.temperature = float(os.getenv("TEMPERATURA", 0.2))

        self.llm = ChatOllama(
            model=self.model,
            base_url=self.base_url,
            temperature=self.temperature,
        )

    def generar_respuesta(self, prompt_text: str) -> str:
        prompt = ChatPromptTemplate.from_template("{pregunta}")
        chain = prompt | self.llm
        res = chain.invoke({"pregunta": prompt_text})
        return getattr(res, "content", str(res))

    async def generar_respuesta_async(self, prompt_text: str) -> str:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.generar_respuesta, prompt_text)
