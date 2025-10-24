from typing import Optional, Dict, Any
import time
from ..procesos_cognitivos import PipelineCognitivo

class AsistenteIA:
    def __init__(self, modelo_llm: Optional[object] = None):
        self.modelo_llm = modelo_llm
        try:
            self.pipeline = PipelineCognitivo(modelo_llm=modelo_llm)
        except Exception as e:
            print(f"Error inicializando AsistenteIA: {e}")
            raise

    async def generar_solucion(
        self,
        enunciado: str,
        lenguaje: str = "python",
        nivel: str = "intermedio",
        detalle: str = "estandar",
    ) -> Dict[str, Any]:
        try:
            if not isinstance(enunciado, str) or not enunciado.strip():
                raise ValueError("El enunciado no puede estar vacío")

            inicio = time.time()

            data = await self.pipeline.ejecutar(
                enunciado=enunciado.strip(),
                lenguaje=lenguaje,
                nivel=nivel,
                detalle=detalle,
            )

            duracion_ms = int((time.time() - inicio) * 1000)

            if not isinstance(data, dict) or "etapas" not in data:
                raise ValueError("Respuesta inválida del pipeline")

            data.setdefault("metadatos", {})
            data["metadatos"]["duracion_ms"] = duracion_ms
            data["metadatos"].setdefault("modelo", "ollama")

            return data

        except Exception as e:
            print(f"Error en AsistenteIA.generar_solucion: {e}")
            return {
                "etapas": {
                    "analisis": "",
                    "pseudocodigo": "",
                    "diagrama_texto": "",
                    "diagrama_mermaid": "",
                    "codigo_python": "" if lenguaje == "python" else None,
                    "codigo_java": "" if lenguaje == "java" else None,
                    "ejemplo_ejecucion": "",
                    "explicacion": "",
                    "conclusion": "",
                },
                "trazabilidad": [
                    {"etapa": "error", "resumen": f"No fue posible generar la solución: {e}"}
                ],
                "metadatos": {"modelo": "ollama", "duracion_ms": 0},
            }
