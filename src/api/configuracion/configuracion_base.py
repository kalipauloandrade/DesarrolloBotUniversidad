import os

class ConfiguracionBase:
    def __init__(self):
        try:
            self.nombre_proyecto = os.getenv("NOMBRE_PROYECTO", "Asistente Algorítmico")
            self.version = "1.0.0"
            self.autor = "Universidad Mariano Gálvez de Guatemala"
            self.descripcion = "Asistente digital para resolver problemas algorítmicos paso a paso"
        except Exception as e:
            print(f"Error cargando configuración base: {e}")
            raise

    def obtener_info(self):
        try:
            return {
                "nombre": self.nombre_proyecto,
                "version": self.version,
                "autor": self.autor,
                "descripcion": self.descripcion
            }
        except Exception as e:
            print(f"Error obteniendo información base: {e}")
            raise
