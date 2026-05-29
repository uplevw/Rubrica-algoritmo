class Cancion:
    def __init__(self, identificador, titulo, artista, album, duracion):
        self.id = identificador
        self.titulo = titulo
        self.artista = artista
        self.album = album
        self.duracion = duracion

    def mostrar_info(self):
        return f"{self.id}. {self.titulo} - {self.artista} | Album: {self.album} | Duracion: {self.duracion}"

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "artista": self.artista,
            "album": self.album,
            "duracion": self.duracion,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["titulo"],
            data["artista"],
            data["album"],
            data["duracion"],
        )

