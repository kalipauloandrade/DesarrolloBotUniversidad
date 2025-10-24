import os

class Ajustes:
    def __init__(self):
        try:
            self.nombre = "Asistente Algorítmico"
            self.version = "1.0.0"

            self.proveedor_llm = os.getenv("PROVEEDOR_LLM", "ollama")
            self.modelo_llm = os.getenv("OLLAMA_MODEL", "phi3")
            self.temperatura = float(os.getenv("TEMPERATURA", 0.3))
            self.max_tokens = int(os.getenv("MAX_TOKENS", 2048))
            self.url_ollama = os.getenv("OLLAMA_URL", "http://localhost:11434")
        except Exception as e:
            print(f"Error ajustes: {e}")
            raise

    def dict(self):
        try:
            return {
                "nombre": self.nombre,
                "version": self.version,
                "proveedor_llm": self.proveedor_llm,
                "modelo_llm": self.modelo_llm,
                "temperatura": self.temperatura,
                "max_tokens": self.max_tokens,
                "url_ollama": self.url_ollama
            }
        except Exception as e:
            print(f"Error ajustes.dict: {e}")
            raise
