import os
from dotenv import load_dotenv

def cargar_entorno():
    try:
        load_dotenv()
        vars_req = ["OLLAMA_URL", "OLLAMA_MODEL"]
        for v in vars_req:
            if not os.getenv(v):
                print(f"Advertencia: Variable no definida en .env → {v}")
        print("Entorno cargado correctamente (Ollama)")
        return {
            "OLLAMA_URL": os.getenv("OLLAMA_URL", "http://localhost:11434"),
            "OLLAMA_MODEL": os.getenv("OLLAMA_MODEL", "phi3"),
            "NOMBRE_PROYECTO": os.getenv("NOMBRE_PROYECTO", "Asistente Algorítmico")
        }
    except Exception as e:
        print(f"Error entorno: {e}")
        raise
