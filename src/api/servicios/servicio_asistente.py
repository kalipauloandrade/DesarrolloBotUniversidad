from ..procesos_cognitivos import PipelineCognitivo
from ..servicios.utils_servicios import limpiar_texto

class ServicioAsistente:
    def __init__(self):
        try:
            self.pipeline = PipelineCognitivo()
        except Exception as e:
            print(f"Error inicializando ServicioAsistente: {e}")
            raise

    def procesar_mensaje(self, mensaje: str, contexto: str = ""):
        try:
            if not isinstance(mensaje, str) or not mensaje.strip():
                raise ValueError("Mensaje inválido")

            texto = limpiar_texto(mensaje)
            contexto_limpio = limpiar_texto(contexto) if contexto else ""
            prompt = f"Contexto: {contexto_limpio}\nUsuario: {texto}\nAsistente:"

            resultado = self.pipeline.cadena.invoke({"input": prompt})

            if hasattr(resultado, "content"):
                resultado = resultado.content
            elif isinstance(resultado, dict) and "content" in resultado:
                resultado = resultado["content"]

            if not resultado or not isinstance(resultado, str):
                raise ValueError("No se obtuvo una respuesta válida del modelo")

            return {"respuesta": resultado.strip(), "estado": "exitoso"}
        except Exception as e:
            return {"respuesta": "", "estado": "error", "detalle": str(e)}
