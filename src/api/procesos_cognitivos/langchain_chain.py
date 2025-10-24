import json
import time
from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import OllamaLLM

from ..configuracion.ajustes import Ajustes
from ..configuracion.configuracion_langchain import FabricaLLM

class CadenaLangChain:
    def __init__(self):
        try:
            self.ajustes = Ajustes()
            self.llm = FabricaLLM(
                modelo=self.ajustes.modelo_llm,
                temperatura=self.ajustes.temperatura
            ).obtener()
        except Exception as e:
            print(f"Error iniciando CadenaLangChain: {e}")
            raise

    def _prompt_json(self, enunciado: str, lenguaje: str, nivel: str, detalle: str) -> str:
        plantilla = (
            "Eres un asistente experto en algoritmos. Devuelve SOLO un JSON válido con las claves:\n"
            "etapas:{analisis,pseudocodigo,diagrama_texto,diagrama_mermaid,codigo_python,codigo_java,ejemplo_ejecucion,explicacion,conclusion},\n"
            "trazabilidad:[{etapa,resumen}],\n"
            "metadatos:{modelo,nota}\n"
            f"Lenguaje_de_codigo_objetivo:{lenguaje}. Nivel:{nivel}. Detalle:{detalle}.\n"
            f"Enunciado: «{enunciado}»\n"
            "No incluyas texto adicional fuera del JSON."
        )
        return plantilla

    def resolver(self, enunciado: str, lenguaje: str = "python", nivel: str = "intermedio", detalle: str = "estandar") -> Dict[str, Any]:
        import json
        import time
        from langchain_core.messages import SystemMessage, HumanMessage

        inicio = time.time()
        try:
            if not enunciado or not isinstance(enunciado, str):
                raise ValueError("Enunciado inválido")

            mensajes = [
                SystemMessage(content="Sigue instrucciones estrictas y responde **solo en JSON válido (con comillas dobles)**."),
                HumanMessage(content=self._prompt_json(enunciado, lenguaje, nivel, detalle)),
            ]

            respuesta = self.llm.invoke(mensajes)
            contenido = getattr(respuesta, "content", str(respuesta)).strip()

            # Intentar decodificar directamente
            try:
                data = json.loads(contenido)
            except json.JSONDecodeError:
                # Si falla, intentar limpiar el contenido
                if "{" in contenido and "}" in contenido:
                    limpio = contenido[contenido.find("{"): contenido.rfind("}") + 1]
                    try:
                        data = json.loads(limpio)
                    except json.JSONDecodeError as je:
                        raise ValueError(f"No se pudo decodificar JSON válido desde la respuesta del modelo: {je}")
                else:
                    raise ValueError("La respuesta del modelo no contiene JSON")

            # Validar estructura esperada
            if not isinstance(data, dict) or "etapas" not in data or "trazabilidad" not in data:
                raise ValueError("Estructura de respuesta incompleta o inválida")

            # Metadatos
            duracion = int((time.time() - inicio) * 1000)
            metadatos = data.get("metadatos", {})
            metadatos.update({
                "modelo": self.ajustes.modelo_llm,
                "duracion_ms": duracion
            })
            data["metadatos"] = metadatos

            return data

        except Exception as e:
            print(f"Error en CadenaLangChain.resolver: {e}")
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
                    "conclusion": ""
                },
                "trazabilidad": [{"etapa": "error", "resumen": "No fue posible generar las etapas"}],
                "metadatos": {
                    "modelo": getattr(self.ajustes, "modelo_llm", "desconocido"),
                    "duracion_ms": int((time.time() - inicio) * 1000),
                    "error": str(e)
                },
                "respuesta": ""
            }


