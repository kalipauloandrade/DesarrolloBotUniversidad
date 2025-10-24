from fastapi.responses import JSONResponse
import time

class SaludControlador:
    async def estado(self):
        try:
            inicio = time.time()
            payload = {"estado": "ok", "timestamp": int(time.time()*1000)}
            duracion = int((time.time() - inicio) * 1000)
            payload["latencia_ms"] = duracion
            return JSONResponse(status_code=200, content=payload)
        except Exception as e:
            print(f"Error en SaludControlador.estado: {e}")
            return JSONResponse(status_code=500, content={"detalle": "Error interno en verificación de salud"})
