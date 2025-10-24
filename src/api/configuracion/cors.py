from fastapi.middleware.cors import CORSMiddleware

def configurar_cors(app):
    try:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
        print("CORS listo")
    except Exception as e:
        print(f"Error CORS: {e}")
        raise
