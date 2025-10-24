from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from ..rutas_principales import router as rutas

def crear_app() -> FastAPI:
    try:
        app = FastAPI(
            title="Asistente Algorítmico",
            description="API que implementa las siete etapas de resolución de problemas",
            version="1.0.0"
        )
        try:
            app.add_middleware(
                CORSMiddleware,
                allow_origins=["*"],
                allow_credentials=True,
                allow_methods=["*"],
                allow_headers=["*"],
            )
            print("CORS configurado correctamente")
        except Exception as e:
            print(f"Error configurando CORS: {e}")
            raise

        try:
            app.include_router(rutas)
            print("Rutas incluidas correctamente")
        except Exception as e:
            print(f"Error incluyendo rutas: {e}")
            raise

        @app.get("/")
        async def root():
            return JSONResponse(status_code=200, content={"mensaje": "Bienvenido a la API de DesarrolloBotUniversidad", "status": "OK"})

        @app.exception_handler(HTTPException)
        async def manejar_http_exception(request: Request, exc: HTTPException):
            return JSONResponse(status_code=exc.status_code, content={"detalle": exc.detail})

        @app.exception_handler(Exception)
        async def manejar_excepciones(request: Request, exc: Exception):
            print(f"Error no controlado en {request.url}: {exc}")
            return JSONResponse(status_code=500, content={"detalle": "Error interno del servidor"})

        return app
    except Exception as e:
        print(f"Error creando la aplicación FastAPI: {e}")
        raise
