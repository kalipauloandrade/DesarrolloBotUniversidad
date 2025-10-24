from ..procesos_cognitivos import PipelineCognitivo
from ..servicios.utils_servicios import limpiar_texto

class GeneradorCodigo:
    def __init__(self):
        self.pipeline = PipelineCognitivo()

    def generar(self, descripcion: str, lenguaje: str = "python"):
        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ValueError("Descripción inválida")

        texto = limpiar_texto(descripcion)
        resultado = self.pipeline.cadena.invoke({
            "input": f"Genera código en {lenguaje} para el siguiente problema: {texto}"
        })

        if hasattr(resultado, "content"):
            resultado = resultado.content
        elif isinstance(resultado, dict) and "content" in resultado:
            resultado = resultado["content"]

        if not resultado or not isinstance(resultado, str):
            raise ValueError("No se obtuvo un resultado válido del modelo")

        return {"codigo": resultado.strip(), "lenguaje": lenguaje, "estado": "exitoso"}
