class Playlist:
    def __init__(self, nombre):
        self.nombre = nombre
        self.canciones = []

    def agregar_cancion(self, cancion):
        for actual in self.canciones:
            if actual.id == cancion.id:
                return False

        self.canciones.append(cancion)
        return True

    def eliminar_cancion(self, id_cancion):
        for cancion in self.canciones:
            if cancion.id == id_cancion:
                self.canciones.remove(cancion)
                return True

        return False

    def esta_vacia(self):
        return len(self.canciones) == 0

    def mostrar_canciones(self):
        if self.esta_vacia():
            return "La playlist no tiene canciones."

        lineas = [f"Playlist: {self.nombre}"]
        for cancion in self.canciones:
            lineas.append(cancion.mostrar_info())
        return "\n".join(lineas)

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "canciones": [cancion.id for cancion in self.canciones],
        }

