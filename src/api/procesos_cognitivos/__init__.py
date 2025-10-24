
from .pipeline import PipelineCognitivo
from .prompts import obtener_prompt_por_tipo

try:
    # Importa opcionalmente LangChain si está disponible
    from .langchain_chain import CadenaLangChain
except ImportError:
    CadenaLangChain = None
    print("LangChain no disponible. Se usará Ollama directamente.")