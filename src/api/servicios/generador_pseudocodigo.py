from ..procesos_cognitivos import PipelineCognitivo
from ..servicios.utils_servicios import limpiar_texto

class GeneradorPseudocodigo:
    def __init__(self):
        self.pipeline = PipelineCognitivo()

    def generar(self, descripcion: str):
        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ValueError("Descripción inválida")

        texto = limpiar_texto(descripcion)
        prompt = f"Genera el pseudocódigo estructurado del siguiente problema: {texto}"

        resultado = self.pipeline.cadena.invoke({"input": prompt})

        if hasattr(resultado, "content"):
            resultado = resultado.content
        elif isinstance(resultado, dict) and "content" in resultado:
            resultado = resultado["content"]

        if not resultado or not isinstance(resultado, str):
            raise ValueError("No se obtuvo un resultado válido del modelo")

        return {"pseudocodigo": resultado.strip(), "estado": "exitoso"}
