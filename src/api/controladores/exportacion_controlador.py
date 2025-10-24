from fastapi.responses import JSONResponse

class ExportacionControlador:
    def __init__(self, servicio_docs):
        self.servicio = servicio_docs

    def _validar_payload(self, enunciado, etapas, metadatos):
        if not isinstance(enunciado, str) or not enunciado.strip():
            return "Enunciado inválido"
        if not isinstance(etapas, dict) or not etapas:
            return "Estructura de etapas inválida"
        if not isinstance(metadatos, dict):
            return "Estructura de metadatos inválida"
        return None

    async def exportar_word(self, enunciado: str, etapas: dict, metadatos: dict):
        try:
            error = self._validar_payload(enunciado, etapas, metadatos)
            if error:
                return JSONResponse(status_code=400, content={"detalle": error})
            resultado = await self.servicio.generar_word(enunciado=enunciado, etapas=etapas, metadatos=metadatos)
            if not isinstance(resultado, dict) or not resultado.get("contenido_base64"):
                return JSONResponse(status_code=500, content={"detalle": "Fallo generando documento Word"})
            return JSONResponse(status_code=200, content=resultado)
        except Exception as e:
            print(f"Error en ExportacionControlador.exportar_word: {e}")
            return JSONResponse(status_code=500, content={"detalle": "Error interno exportando Word"})

    async def exportar_ppt(self, enunciado: str, etapas: dict, metadatos: dict):
        try:
            error = self._validar_payload(enunciado, etapas, metadatos)
            if error:
                return JSONResponse(status_code=400, content={"detalle": error})
            resultado = await self.servicio.generar_ppt(enunciado=enunciado, etapas=etapas, metadatos=metadatos)
            if not isinstance(resultado, dict) or not resultado.get("contenido_base64"):
                return JSONResponse(status_code=500, content={"detalle": "Fallo generando presentación"})
            return JSONResponse(status_code=200, content=resultado)
        except Exception as e:
            print(f"Error en ExportacionControlador.exportar_ppt: {e}")
            return JSONResponse(status_code=500, content={"detalle": "Error interno exportando PowerPoint"})
