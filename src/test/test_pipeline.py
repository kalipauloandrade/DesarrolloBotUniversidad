import asyncio
from src.api.procesos_cognitivos.pipeline import PipelineCognitivo

async def test_pipeline():
    pipeline = PipelineCognitivo()
    resultado = await pipeline.ejecutar(
        enunciado="Crea una función en Python que calcule la serie de Fibonacci hasta un número dado",
        lenguaje="python",
        nivel="intermedio",
        detalle="detallado"
    )
    print(resultado)

if __name__ == "__main__":
    asyncio.run(test_pipeline())
