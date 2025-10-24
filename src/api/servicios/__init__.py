# src/api/servicios/__init__.py

from .asistente_ia import AsistenteIA
from .ejecutor_codigo import EjecutorCodigo
from .generador_codigo import GeneradorCodigo
from .generador_diagrama import GeneradorDiagrama
from .generador_pseudocodigo import GeneradorPseudocodigo
from .servicio_asistente import ServicioAsistente
from .utils_servicios import limpiar_texto, sanitize_filename, to_snake_case
from .ollama_service import OllamaService  

__all__ = [
    "AsistenteIA",
    "EjecutorCodigo",
    "GeneradorCodigo",
    "GeneradorDiagrama",
    "GeneradorPseudocodigo",
    "ServicioAsistente",
    "OllamaService",          
    "limpiar_texto",
    "sanitize_filename",
    "to_snake_case",
    "inicializar_servicios",
]

def inicializar_servicios():
    return {
        "asistente": ServicioAsistente(),
        "codigo": GeneradorCodigo(),
        "diagrama": GeneradorDiagrama(),
        "pseudocodigo": GeneradorPseudocodigo(),
        "ejecutor": EjecutorCodigo(),
        "ollama": OllamaService(),   
    }
