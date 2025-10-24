from fastapi import APIRouter
from api.servicios.ollama_service import OllamaService

router = APIRouter()
ollama_service = OllamaService()

@router.get("/test_ollama")
def probar_ollama():
    prompt = "Explícame en una frase qué es FastAPI."
    respuesta = ollama_service.generar_respuesta(prompt)
    return {"prompt": prompt, "respuesta": respuesta}
