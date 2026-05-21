import json
import os

class JsonUtil:

    @staticmethod
    def leer_json(ruta):
        """
        Lee un archivo JSON y retorna su contenido.
        """
        #Verifica si el archivo existe antes
        if not os.path.exists(ruta):
            return []
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except json.JSONDecodeError:
            return []

    @staticmethod
    def guardar_json(ruta, datos):
        """
        Guarda datos en un archivo JSON.
        """
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)