from src.biblioteca import Biblioteca


class AppSpotify:
    def __init__(self):
        self.biblioteca = Biblioteca()
        self.usuario_actual = None

    def ejecutar(self):
        while True:
            if self.usuario_actual is None:
                if not self.menu_principal():
                    break
            else:
                if not self.menu_usuario():
                    break

    def menu_principal(self):
        print("\n=== MINI SPOTIFY ===")
        print("1. Registrarse")
        print("2. Iniciar sesion")
        print("3. Ver canciones")
        print("4. Buscar canciones")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            self.registrar_usuario()
        elif opcion == "2":
            self.iniciar_sesion()
        elif opcion == "3":
            self.mostrar_canciones()
        elif opcion == "4":
            self.buscar_canciones()
        elif opcion == "5":
            print("Gracias por usar Mini Spotify.")
            return False
        else:
            print("Opcion no valida.")

        return True

    def menu_usuario(self):
        print(f"\n=== MENU DE {self.usuario_actual.nombre_usuario.upper()} ===")
        print("1. Ver canciones")
        print("2. Crear playlist")
        print("3. Ver mis playlists")
        print("4. Agregar cancion a playlist")
        print("5. Gestionar favoritos")
        print("6. Ver favoritos")
        print("7. Escuchar cancion")
        print("8. Cerrar sesion")
        print("9. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            self.mostrar_canciones()
        elif opcion == "2":
            self.crear_playlist()
        elif opcion == "3":
            self.ver_playlists()
        elif opcion == "4":
            self.agregar_cancion_a_playlist()
        elif opcion == "5":
            self.gestionar_favoritos()
        elif opcion == "6":
            self.ver_favoritos()
        elif opcion == "7":
            self.escuchar_cancion()
        elif opcion == "8":
            self.cerrar_sesion()
        elif opcion == "9":
            print("Gracias por usar Mini Spotify.")
            return False
        else:
            print("Opcion no valida.")

        return True

    def registrar_usuario(self):
        print("\n--- Registro de usuario ---")
        nombre = input("Ingrese nombre de usuario: ").strip()
        clave = input("Ingrese clave: ").strip()

        if not nombre or not clave:
            print("No puede dejar campos vacios.")
            return

        if self.biblioteca.registrar_usuario(nombre, clave):
            print("Usuario registrado correctamente.")
        else:
            print("Ese nombre de usuario ya existe.")

    def iniciar_sesion(self):
        print("\n--- Iniciar sesion ---")
        nombre = input("Ingrese nombre de usuario: ").strip()
        clave = input("Ingrese clave: ").strip()

        usuario = self.biblioteca.autenticar(nombre, clave)
        if usuario:
            self.usuario_actual = usuario
            print(f"Bienvenido, {usuario.nombre_usuario}.")
        else:
            print("Usuario o clave incorrectos.")

    def cerrar_sesion(self):
        print(f"Hasta luego, {self.usuario_actual.nombre_usuario}.")
        self.usuario_actual = None

    def mostrar_canciones(self):
        print("\n--- Canciones disponibles ---")
        for cancion in self.biblioteca.listar_canciones():
            print(cancion.mostrar_info())

    def buscar_canciones(self):
        texto = input("\nIngrese el titulo, artista o album a buscar: ").strip()
        resultados = self.biblioteca.buscar_canciones(texto)

        if not resultados:
            print("No se encontraron canciones.")
            return

        print("\n--- Resultados ---")
        for cancion in resultados:
            print(cancion.mostrar_info())

    def crear_playlist(self):
        nombre_playlist = input("\nNombre de la playlist: ").strip()

        if not nombre_playlist:
            print("Debe escribir un nombre.")
            return

        if self.usuario_actual.crear_playlist(nombre_playlist):
            self.biblioteca.guardar_usuarios()
            print("Playlist creada correctamente.")
        else:
            print("Ya existe una playlist con ese nombre.")

    def ver_playlists(self):
        print("\n--- Mis playlists ---")

        if not self.usuario_actual.playlists:
            print("No tiene playlists creadas.")
            return

        for playlist in self.usuario_actual.playlists.values():
            print(playlist.mostrar_canciones())
            print("-" * 50)

    def agregar_cancion_a_playlist(self):
        if not self.usuario_actual.playlists:
            print("\nPrimero debe crear una playlist.")
            return

        self.mostrar_canciones()
        try:
            id_cancion = int(input("Ingrese el id de la cancion: "))
        except ValueError:
            print("Debe ingresar un numero.")
            return

        cancion = self.biblioteca.obtener_cancion(id_cancion)
        if not cancion:
            print("La cancion no existe.")
            return

        print("\nPlaylists disponibles:")
        for nombre_playlist in self.usuario_actual.playlists:
            print(f"- {nombre_playlist}")

        nombre_playlist = input("Escriba el nombre de la playlist: ").strip()

        if self.usuario_actual.agregar_a_playlist(nombre_playlist, cancion):
            self.biblioteca.guardar_usuarios()
            print("Cancion agregada correctamente.")
        else:
            print("No se pudo agregar la cancion. Revise si la playlist existe o si ya estaba agregada.")

    def gestionar_favoritos(self):
        self.mostrar_canciones()

        try:
            id_cancion = int(input("Ingrese el id de la cancion: "))
        except ValueError:
            print("Debe ingresar un numero.")
            return

        cancion = self.biblioteca.obtener_cancion(id_cancion)
        if not cancion:
            print("La cancion no existe.")
            return

        print("1. Agregar a favoritos")
        print("2. Quitar de favoritos")
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            if self.usuario_actual.agregar_favorito(id_cancion):
                self.biblioteca.guardar_usuarios()
                print("Cancion agregada a favoritos.")
            else:
                print("La cancion ya estaba en favoritos.")
        elif opcion == "2":
            if self.usuario_actual.quitar_favorito(id_cancion):
                self.biblioteca.guardar_usuarios()
                print("Cancion eliminada de favoritos.")
            else:
                print("La cancion no estaba en favoritos.")
        else:
            print("Opcion no valida.")

    def ver_favoritos(self):
        print("\n--- Mis favoritos ---")

        if not self.usuario_actual.favoritos:
            print("Todavia no tiene canciones favoritas.")
            return

        for id_cancion in self.usuario_actual.favoritos:
            cancion = self.biblioteca.obtener_cancion(id_cancion)
            if cancion:
                print(cancion.mostrar_info())

    def escuchar_cancion(self):
        self.mostrar_canciones()

        try:
            id_cancion = int(input("Ingrese el id de la cancion que quiere escuchar: "))
        except ValueError:
            print("Debe ingresar un numero.")
            return

        cancion = self.biblioteca.obtener_cancion(id_cancion)
        if cancion:
            print(f"\nReproduciendo: {cancion.titulo} - {cancion.artista}")
        else:
            print("La cancion no existe.")

