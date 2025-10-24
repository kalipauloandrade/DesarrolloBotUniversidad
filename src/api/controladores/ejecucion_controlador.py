from fastapi.responses import JSONResponse

class EjecucionControlador:
    def __init__(self, servicio_ejecucion):
        self.servicio = servicio_ejecucion

    async def ejecutar(self, lenguaje: str, codigo: str, entrada: str = ""):
        try:
            if not isinstance(lenguaje, str) or not lenguaje.strip():
                return JSONResponse(status_code=400, content={"detalle": "Lenguaje inválido"})
            if not isinstance(codigo, str) or not codigo.strip():
                return JSONResponse(status_code=400, content={"detalle": "Código vacío"})
            resultado = await self.servicio.ejecutar_codigo(lenguaje=lenguaje, codigo=codigo, entrada=entrada)
            if not isinstance(resultado, dict):
                return JSONResponse(status_code=500, content={"detalle": "Respuesta inválida del servicio"})
            return JSONResponse(status_code=200, content=resultado)
        except Exception as e:
            print(f"Error en EjecucionControlador.ejecutar: {e}")
            return JSONResponse(status_code=500, content={"detalle": "Error interno ejecutando el código"})
