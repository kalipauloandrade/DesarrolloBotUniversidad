import subprocess
import tempfile
import os
import sys
import asyncio
import shutil


class EjecutorCodigo:
    """
    Servicio que ejecuta código en Python, Java o JavaScript
    de forma segura usando archivos temporales.
    """

    def __init__(self):
        self.extensiones = {
            "python": ".py",
            "java": ".java",
            "javascript": ".js"
        }

    async def ejecutar_codigo(self, codigo: str, lenguaje: str = "python", entrada: str = "") -> dict:
        """
        Ejecuta código en el lenguaje especificado.
        Retorna un dict con 'stdout', 'stderr' y 'exit_code'.
        """
        if not codigo or not isinstance(codigo, str):
            return {"stdout": "", "stderr": "Código inválido", "exit_code": 1}
        if lenguaje not in self.extensiones:
            return {"stdout": "", "stderr": f"Lenguaje no soportado: {lenguaje}", "exit_code": 1}

        archivo_path = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=self.extensiones[lenguaje], mode="w", encoding="utf-8") as archivo:
                archivo.write(codigo)
                archivo.flush()
                archivo_path = archivo.name

            if lenguaje == "python":
                comando = [sys.executable, archivo_path]
            elif lenguaje == "java":
                nombre_clase = os.path.splitext(os.path.basename(archivo_path))[0]
                compilacion = subprocess.run(["javac", archivo_path], capture_output=True, text=True)
                if compilacion.returncode != 0:
                    return {"stdout": "", "stderr": compilacion.stderr, "exit_code": compilacion.returncode}
                comando = ["java", nombre_clase]
            elif lenguaje == "javascript":
                comando = ["node", archivo_path]

            proceso = await asyncio.create_subprocess_exec(
                *comando,
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            stdout, stderr = await asyncio.wait_for(
                proceso.communicate(input=entrada.encode() if entrada else None),
                timeout=10
            )

            return {
                "stdout": stdout.decode().strip(),
                "stderr": stderr.decode().strip(),
                "exit_code": proceso.returncode,
            }

        except asyncio.TimeoutError:
            return {"stdout": "", "stderr": "Tiempo de ejecución excedido (10s)", "exit_code": 124}
        except Exception as e:
            return {"stdout": "", "stderr": f"Error al ejecutar código: {e}", "exit_code": 1}
        finally:
            if archivo_path and os.path.exists(archivo_path):
                try:
                    os.remove(archivo_path)
                except Exception:
                    pass
            if lenguaje == "java":
                class_file = os.path.splitext(archivo_path)[0] + ".class"
                if os.path.exists(class_file):
                    try:
                        os.remove(class_file)
                    except Exception:
                        pass
