import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from .controladores.solucion_controlador import SolucionControlador
from .controladores.ejecucion_controlador import EjecucionControlador
from .controladores.exportacion_controlador import ExportacionControlador
from .controladores.salud_controlador import SaludControlador
from .servicios.asistente_ia import AsistenteIA
from .servicios.ejecutor_codigo import EjecutorCodigo
from .servicios.ollama_service import OllamaService

router = APIRouter(prefix="/api", tags=["api"])

ollama_model = OllamaService(
    model_name=os.getenv("OLLAMA_MODEL", "phi3"),
    base_url=os.getenv("OLLAMA_URL", "http://localhost:11434")
)

# OJO: pasa el servicio, no .llm
sol_ctrl = SolucionControlador(AsistenteIA(ollama_model))
exe_ctrl = EjecucionControlador(EjecutorCodigo())
exp_ctrl = ExportacionControlador(servicio_docs=None)
health_ctrl = SaludControlador()

class SolveReq(BaseModel):
    problem_statement: str = Field(min_length=3)
    language: str = "python"
    detail: str = "estandar"
    level: str = "intermedio"

class ExecReq(BaseModel):
    language: str = "python"
    code: str = Field(min_length=1)
    stdin: str = ""

class ExportReq(BaseModel):
    enunciado: str = Field(min_length=3)
    etapas: dict
    metadatos: dict

@router.get("/health")
async def health():
    try:
        return await health_ctrl.estado()
    except Exception as e:
        print(f"Error en /health: {e}")
        raise HTTPException(status_code=500, detail="Error interno")

@router.post("/solve")
async def solve(req: SolveReq):
    try:
        return await sol_ctrl.generar_solucion(
            enunciado=req.problem_statement,
            nivel=req.level
            # Si quieres usarlo de verdad en el pipeline:
            # , lenguaje=req.language, detalle=req.detail
        )
    except Exception as e:
        print(f"Error en /solve: {e}")
        raise HTTPException(status_code=500, detail="Error interno")

@router.post("/execute")
async def execute(req: ExecReq):
    try:
        return await exe_ctrl.ejecutar(
            lenguaje=req.language,
            codigo=req.code,
            entrada=req.stdin
        )
    except Exception as e:
        print(f"Error en /execute: {e}")
        raise HTTPException(status_code=500, detail="Error interno")

@router.post("/export/word")
async def export_word(req: ExportReq):
    try:
        if exp_ctrl.servicio is None:
            raise HTTPException(status_code=501, detail="Exportación no implementada")
        return await exp_ctrl.exportar_word(
            enunciado=req.enunciado,
            etapas=req.etapas,
            metadatos=req.metadatos
        )
    except HTTPException as he:
        print(f"Error controlado en /export/word: {he.detail}")
        raise
    except Exception as e:
        print(f"Error en /export/word: {e}")
        raise HTTPException(status_code=500, detail="Error interno")

@router.post("/export/ppt")
async def export_ppt(req: ExportReq):
    try:
        if exp_ctrl.servicio is None:
            raise HTTPException(status_code=501, detail="Exportación no implementada")
        return await exp_ctrl.exportar_ppt(
            enunciado=req.enunciado,
            etapas=req.etapas,
            metadatos=req.metadatos
        )
    except HTTPException as he:
        print(f"Error controlado en /export/ppt: {he.detail}")
        raise
    except Exception as e:
        print(f"Error en /export/ppt: {e}")
        raise HTTPException(status_code=500, detail="Error interno")

@router.get("/_debug/ollama")
async def _debug_ollama():
    try:
        o = OllamaService(
            model_name=os.getenv("OLLAMA_MODEL", "phi3"),
            base_url=os.getenv("OLLAMA_URL", "http://localhost:11434")
        )
        txt = o.generar_respuesta("Di 'OK Ollama' y nada más.")
        return {"ok": True, "respuesta": txt}
    except Exception as e:
        return {"ok": False, "error": str(e)}
