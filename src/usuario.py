from src.playlist import Playlist


class Usuario:
    def __init__(self, nombre_usuario, clave):
        self.nombre_usuario = nombre_usuario
        self.clave = clave
        self.playlists = {}
        self.favoritos = []

    def crear_playlist(self, nombre_playlist):
        if nombre_playlist in self.playlists:
            return False

        self.playlists[nombre_playlist] = Playlist(nombre_playlist)
        return True

    def agregar_a_playlist(self, nombre_playlist, cancion):
        playlist = self.playlists.get(nombre_playlist)
        if not playlist:
            return False

        return playlist.agregar_cancion(cancion)

    def agregar_favorito(self, id_cancion):
        if id_cancion in self.favoritos:
            return False

        self.favoritos.append(id_cancion)
        return True

    def quitar_favorito(self, id_cancion):
        if id_cancion not in self.favoritos:
            return False

        self.favoritos.remove(id_cancion)
        return True

    def to_dict(self):
        return {
            "nombre_usuario": self.nombre_usuario,
            "clave": self.clave,
            "favoritos": self.favoritos,
            "playlists": [playlist.to_dict() for playlist in self.playlists.values()],
        }

    @classmethod
    def from_dict(cls, data, canciones_disponibles):
        usuario = cls(data["nombre_usuario"], data["clave"])
        usuario.favoritos = data.get("favoritos", [])

        for playlist_data in data.get("playlists", []):
            playlist = Playlist(playlist_data["nombre"])

            for id_cancion in playlist_data.get("canciones", []):
                cancion = canciones_disponibles.get(id_cancion)
                if cancion:
                    playlist.agregar_cancion(cancion)

            usuario.playlists[playlist.nombre] = playlist

        return usuario

