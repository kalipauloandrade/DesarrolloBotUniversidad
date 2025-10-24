import os
from fastapi import HTTPException
from langchain_ollama import ChatOllama

class FabricaLLM:
    def __init__(self, modelo: str | None = None, temperatura: float = 0.3):
        try:
            self.modelo = modelo or os.getenv("OLLAMA_MODEL", "phi3")
            self.base_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
            self.temperatura = float(os.getenv("TEMPERATURA", temperatura))
            self.llm = ChatOllama(
                model=self.modelo,
                base_url=self.base_url,
                temperature=self.temperatura,
            )
        except Exception as e:
            print(f"Error LLM: {e}")
            raise

    def obtener(self):
        try:
            return self.llm
        except Exception as e:
            print(f"Error obtener LLM: {e}")
            raise HTTPException(status_code=500, detail="Error obteniendo el LLM")
