import os
import logging
from dotenv import load_dotenv
import uvicorn
from .configuracion.configuracion_servidor import crear_app

load_dotenv()

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

try:
    app = crear_app()
except Exception as e:
    logging.exception(f"Error inicializando la aplicación: {e}")
    raise

if __name__ == "__main__":
    try:
        host = os.getenv("APP_HOST", "0.0.0.0")
        port = int(os.getenv("APP_PORT", "8000"))
        reload = os.getenv("APP_RELOAD", "true").lower() == "true"
        proveedor_llm = os.getenv("PROVEEDOR_LLM", "no definido")
        logging.info(f"Iniciando servidor con PROVEEDOR_LLM={proveedor_llm}")
        uvicorn.run(app, host=host, port=port, reload=reload)
    except Exception as e:
        logging.exception(f"Error ejecutando el servidor: {e}")
        raise
