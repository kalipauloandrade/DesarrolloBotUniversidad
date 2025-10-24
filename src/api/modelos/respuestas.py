from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class Etapas(BaseModel):
    analisis: Optional[str] = None
    pseudocodigo: Optional[str] = None
    diagrama_texto: Optional[str] = None
    diagrama_mermaid: Optional[str] = None
    codigo_python: Optional[str] = None
    codigo_java: Optional[str] = None
    ejemplo_ejecucion: Optional[str] = None
    explicacion: Optional[str] = None
    conclusion: Optional[str] = None

class ResumenEtapa(BaseModel):
    etapa: str
    resumen: str

class Metadatos(BaseModel):
    modelo: Optional[str] = None
    duracion_ms: Optional[int] = None
    tokens_entrada: Optional[int] = None
    tokens_salida: Optional[int] = None

class ResolverRespuesta(BaseModel):
    etapas: Etapas
    trazabilidad: List[ResumenEtapa]
    metadatos: Metadatos

class EjecutarRespuesta(BaseModel):
    stdout: str
    stderr: str
    exit_code: int

class ExportarRespuesta(BaseModel):
    contenido_base64: str
    nombre_archivo: str
    tipo_mime: str
    extra: Optional[Dict[str, Any]] = None
