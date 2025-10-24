import re
import logging
from .prompts import obtener_prompt_por_tipo
from ..servicios.ollama_service import OllamaService

logger = logging.getLogger(__name__)

def _desfence(texto: str) -> str:
    if not isinstance(texto, str):
        return str(texto)
    t = texto.strip()
    # elimina ```lang ... ```
    t = re.sub(r"^\s*```[a-zA-Z0-9_+-]*\s*", "", t)
    # elimina cierre ```
    t = re.sub(r"\s*```\s*$", "", t)
    return t.strip()

class PipelineCognitivo:
    def __init__(self, modelo_llm=None):
        self.llm = modelo_llm or OllamaService()

    async def ejecutar(self, enunciado: str, lenguaje="python", nivel="intermedio", detalle="estandar"):
        try:
            logger.debug(f"Iniciando ejecución del pipeline con enunciado: {enunciado}")
            obtener_prompt = obtener_prompt_por_tipo("codigo")
            prompt = obtener_prompt(lenguaje, enunciado)
            logger.debug(f"Prompt generado: {prompt}")

            bruto = await self.llm.generar_respuesta_async(prompt)
            logger.debug(f"Respuesta recibida del modelo: {bruto}")

            codigo = _desfence(bruto)

            etapas = {
                "analisis": f"Análisis inicial del problema en {lenguaje}.",
                "pseudocodigo": "Algoritmo aproximado en pasos.",
                "codigo_python": codigo if lenguaje == "python" else None,
                "codigo_java": codigo if lenguaje == "java" else None,
                "explicacion": "Explicación del enfoque utilizado.",
                "conclusion": "Solución generada exitosamente."
            }

            return {
                "respuesta": codigo,  # <-- para satisfacer SolucionControlador y evitar el warning
                "etapas": etapas,
                "trazabilidad": [
                    {"etapa": "análisis", "resumen": "Se analizó el enunciado."},
                    {"etapa": "código", "resumen": "Se generó el código con Ollama."}
                ],
                "metadatos": {"modelo": "ollama", "nivel": nivel, "detalle": detalle}
            }
        except Exception as e:
            logger.exception(f"Error en PipelineCognitivo.ejecutar: {e}")
            return {
                "respuesta": "",
                "etapas": {"analisis": "", "codigo_python": "", "codigo_java": "", "conclusion": ""},
                "trazabilidad": [{"etapa": "error", "resumen": str(e)}],
                "metadatos": {"modelo": "ollama", "error": True}
            }
