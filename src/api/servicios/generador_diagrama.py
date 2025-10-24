from ..procesos_cognitivos import PipelineCognitivo
from ..servicios.utils_servicios import limpiar_texto

class GeneradorDiagrama:
    def __init__(self):
        self.pipeline = PipelineCognitivo()

    def generar(self, descripcion: str, formato: str = "mermaid"):
        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ValueError("Descripción inválida")

        texto = limpiar_texto(descripcion)
        prompt = f"Genera un diagrama en formato {formato} que represente la siguiente lógica: {texto}"

        resultado = self.pipeline.cadena.invoke({"input": prompt})

        if hasattr(resultado, "content"):
            resultado = resultado.content
        elif isinstance(resultado, dict) and "content" in resultado:
            resultado = resultado["content"]

        if not resultado or not isinstance(resultado, str):
            raise ValueError("No se obtuvo un resultado válido del modelo")

        return {"diagrama": resultado.strip(), "formato": formato, "estado": "exitoso"}
