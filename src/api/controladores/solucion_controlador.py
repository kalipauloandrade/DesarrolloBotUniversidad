# src/api/controladores/solucion_controlador.py
from __future__ import annotations

import logging
import os
from typing import Literal, Dict, Any

from fastapi import HTTPException
from starlette.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_422_UNPROCESSABLE_ENTITY,
    HTTP_502_BAD_GATEWAY,
)

def _get_inline_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        level_name = os.getenv("LOG_LEVEL", "INFO").upper()
        level = getattr(logging, level_name, logging.INFO)
        logger.setLevel(level)
        handler = logging.StreamHandler()
        fmt = logging.Formatter("[%(asctime)s] %(levelname)s %(name)s: %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)
        logger.propagate = False
    return logger

log = _get_inline_logger(__name__)

NivelDificultad = Literal["basico", "intermedio", "avanzado"]

class SolucionControlador:
    def __init__(self, servicio_solucion):
        self.servicio = servicio_solucion

    async def generar_solucion(
        self,
        enunciado: str,
        nivel: NivelDificultad = "intermedio",
        lenguaje: str = "python",
        detalle: str = "estandar",
    ) -> Dict[str, Any]:
        if not isinstance(enunciado, str) or not enunciado.strip():
            raise HTTPException(status_code=HTTP_400_BAD_REQUEST, detail="El enunciado es inválido")

        if not isinstance(nivel, str) or nivel.lower() not in ("basico", "intermedio", "avanzado"):
            raise HTTPException(status_code=HTTP_422_UNPROCESSABLE_ENTITY, detail="Nivel de dificultad inválido")

        try:
            resultado = await self.servicio.generar_solucion(
                enunciado=enunciado.strip(),
                lenguaje=lenguaje,
                nivel=nivel.lower(),
                detalle=detalle,
            )
        except HTTPException:
            raise
        except Exception as e:
            log.exception("Fallo aguas-abajo al generar solución")
            raise HTTPException(
                status_code=HTTP_502_BAD_GATEWAY,
                detail=f"Dependencia falló: {e.__class__.__name__}",
            )

        if not isinstance(resultado, dict):
            log.warning("El servicio devolvió un tipo no-dict. Normalizando a dict.")
            return {"respuesta": str(resultado), "metadatos": {"normalizado": True}}

        resultado.setdefault("etapas", {})
        resultado.setdefault("trazabilidad", [])
        resultado.setdefault("metadatos", {})

        return resultado
