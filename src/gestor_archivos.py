import json
import os


class GestorArchivos:
    def cargar_json(self, ruta, valor_por_defecto):
        if not os.path.exists(ruta):
            return valor_por_defecto

        with open(ruta, "r", encoding="utf-8") as archivo:
            try:
                return json.load(archivo)
            except json.JSONDecodeError:
                return valor_por_defecto

    def guardar_json(self, ruta, datos):
        carpeta = os.path.dirname(ruta)
        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta)

        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

