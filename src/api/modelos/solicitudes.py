from typing import Optional, Literal, Dict, Any
from pydantic import BaseModel, Field, validator

class ResolverSolicitud(BaseModel):
    problem_statement: str = Field(min_length=3)
    language: Literal["python", "java"] = "python"
    detail: Literal["breve", "estandar", "ampliado"] = "estandar"

    @validator("problem_statement")
    def _v_enunciado(cls, v):
        if not v or not v.strip():
            raise ValueError("El enunciado no puede estar vacío")
        return v.strip()

class EjecutarSolicitud(BaseModel):
    language: Literal["python", "java"] = "python"
    code: str = Field(min_length=1)
    stdin: Optional[str] = ""

class ExportarSolicitud(BaseModel):
    enunciado: str = Field(min_length=3)
    etapas: Dict[str, Any]
    metadatos: Dict[str, Any]

    @validator("enunciado")
    def _v_enunciado(cls, v):
        if not v or not v.strip():
            raise ValueError("El enunciado no puede estar vacío")
        return v.strip()
