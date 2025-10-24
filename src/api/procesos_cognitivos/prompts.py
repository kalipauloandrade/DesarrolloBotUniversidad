
def crear_prompt_general(contexto: str, pregunta: str) -> str:
    return (
        "Eres un asistente universitario especializado en resolver problemas de "
        "programación, matemática y lógica.\n\n"
        f"Contexto:\n{contexto}\n\n"
        f"Pregunta:\n{pregunta}\n\n"
        "Analiza y responde de forma clara, estructurada y académica."
    )


def crear_prompt_codigo(lenguaje: str, descripcion: str) -> str:
    return (
        f"Genera código en {lenguaje} según la instrucción:\n{descripcion}\n\n"
        "Devuelve solo el código limpio, sin comentarios ni explicaciones adicionales."
    )


def crear_prompt_docs(tema: str, detalle: str) -> str:
    return (
        f"Redacta documentación técnica sobre:\nTema: {tema}\nDetalle: {detalle}\n\n"
        "Entrega una explicación formal, estructurada y clara."
    )


def obtener_prompt_por_tipo(tipo: str):
    """
    Retorna una función generadora de prompt según el tipo indicado.
    """
    t = (tipo or "").lower()
    if t in ("codigo", "programacion", "pseudocodigo"):
        return crear_prompt_codigo
    if t in ("documentacion", "docs", "explicacion"):
        return crear_prompt_docs
    return crear_prompt_general
