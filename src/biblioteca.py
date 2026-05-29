from pathlib import Path

from src.cancion import Cancion
from src.gestor_archivos import GestorArchivos
from src.usuario import Usuario


class Biblioteca:
    def __init__(self):
        self.gestor = GestorArchivos()
        carpeta_proyecto = Path(__file__).resolve().parent.parent
        self.ruta_canciones = str(carpeta_proyecto / "data" / "canciones.json")
        self.ruta_usuarios = str(carpeta_proyecto / "data" / "usuarios.json")
        self.canciones = {}
        self.usuarios = {}
        self.cargar_datos()

    def cargar_datos(self):
        canciones_data = self.gestor.cargar_json(self.ruta_canciones, [])
        usuarios_data = self.gestor.cargar_json(self.ruta_usuarios, [])

        for item in canciones_data:
            cancion = Cancion.from_dict(item)
            self.canciones[cancion.id] = cancion

        for item in usuarios_data:
            usuario = Usuario.from_dict(item, self.canciones)
            self.usuarios[usuario.nombre_usuario] = usuario

    def guardar_usuarios(self):
        # Se guardan usuarios, playlists y favoritos para no perder el progreso.
        datos = [usuario.to_dict() for usuario in self.usuarios.values()]
        self.gestor.guardar_json(self.ruta_usuarios, datos)

    def registrar_usuario(self, nombre_usuario, clave):
        if nombre_usuario in self.usuarios:
            return False

        self.usuarios[nombre_usuario] = Usuario(nombre_usuario, clave)
        self.guardar_usuarios()
        return True

    def autenticar(self, nombre_usuario, clave):
        usuario = self.usuarios.get(nombre_usuario)
        if usuario and usuario.clave == clave:
            return usuario
        return None

    def listar_canciones(self):
        return list(self.canciones.values())

    def buscar_canciones(self, texto):
        texto = texto.lower()
        resultados = []

        for cancion in self.canciones.values():
            if (
                texto in cancion.titulo.lower()
                or texto in cancion.artista.lower()
                or texto in cancion.album.lower()
            ):
                resultados.append(cancion)

        return resultados

    def obtener_cancion(self, id_cancion):
        return self.canciones.get(id_cancion)
