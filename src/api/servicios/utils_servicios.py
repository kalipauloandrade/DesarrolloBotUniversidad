import re
from typing import Optional

def limpiar_texto(texto: Optional[str]) -> str:
    """
    Limpia texto para uso en prompts, logs o generación de código.
    - Normaliza saltos de línea
    - Colapsa espacios múltiples
    - Elimina espacios al inicio/fin
    """
    if texto is None:
        return ""
    t = str(texto)
    t = t.replace("\r\n", "\n").replace("\r", "\n")    
    t = re.sub(r"[ \t]+", " ", t)                      
    t = re.sub(r"\n{3,}", "\n\n", t)                   
    return t.strip()

def sanitize_filename(name: str) -> str:
    """Quita caracteres inválidos para nombres de archivo."""
    t = limpiar_texto(name)
    t = re.sub(r'[<>:"/\\|?*\x00-\x1F]', "_", t)
    return t[:255] or "output"

def to_snake_case(name: str) -> str:
    """Convierte a snake_case simple."""
    s = re.sub(r"[\-\s]+", "_", name.strip())
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return s.lower()
