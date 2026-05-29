import tkinter as tk
from tkinter import messagebox, ttk

from src.biblioteca import Biblioteca


class InterfazSpotify:
    def __init__(self):
        self.biblioteca = Biblioteca()
        self.usuario_actual = None
        self.cancion_actual = None

        self.ventana = tk.Tk()
        self.ventana.title("Mini Spotify")
        self.ventana.geometry("1050x650")
        self.ventana.minsize(900, 560)
        self.ventana.configure(bg="#111111")

        self.color_fondo = "#111111"
        self.color_panel = "#181818"
        self.color_panel_claro = "#242424"
        self.color_verde = "#1db954"
        self.color_texto = "#f5f5f5"
        self.color_secundario = "#b3b3b3"
        self.color_alerta = "#ffcc4d"

        self.configurar_estilos()
        self.mostrar_login()

    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Treeview",
            background=self.color_panel,
            foreground=self.color_texto,
            fieldbackground=self.color_panel,
            rowheight=28,
            borderwidth=0,
        )
        estilo.configure(
            "Treeview.Heading",
            background=self.color_panel_claro,
            foreground=self.color_texto,
            font=("Segoe UI", 10, "bold"),
        )
        estilo.map("Treeview", background=[("selected", self.color_verde)])

    def ejecutar(self):
        self.ventana.mainloop()

    def limpiar_ventana(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def crear_boton(self, padre, texto, comando, color=None):
        boton = tk.Button(
            padre,
            text=texto,
            command=comando,
            bg=color or self.color_verde,
            fg="#000000",
            activebackground=self.color_alerta,
            activeforeground="#000000",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=14,
            pady=8,
            cursor="hand2",
        )
        return boton

    def crear_label(self, padre, texto, tamano=11, negrita=False, color=None):
        fuente = ("Segoe UI", tamano, "bold" if negrita else "normal")
        return tk.Label(
            padre,
            text=texto,
            bg=padre["bg"],
            fg=color or self.color_texto,
            font=fuente,
        )

    def mostrar_login(self):
        self.limpiar_ventana()

        contenedor = tk.Frame(self.ventana, bg=self.color_fondo)
        contenedor.pack(fill="both", expand=True)

        panel_izquierdo = tk.Frame(contenedor, bg=self.color_verde, width=360)
        panel_izquierdo.pack(side="left", fill="both")
        panel_izquierdo.pack_propagate(False)

        tk.Label(
            panel_izquierdo,
            text="Mini\nSpotify",
            bg=self.color_verde,
            fg="#000000",
            font=("Segoe UI", 34, "bold"),
            justify="left",
        ).pack(anchor="w", padx=34, pady=(70, 12))

        tk.Label(
            panel_izquierdo,
            text="Proyecto final de POO\ncon manejo de archivos JSON",
            bg=self.color_verde,
            fg="#111111",
            font=("Segoe UI", 13),
            justify="left",
        ).pack(anchor="w", padx=36)

        tk.Label(
            panel_izquierdo,
            text="Usuarios, canciones,\nplaylists y favoritos.",
            bg=self.color_verde,
            fg="#111111",
            font=("Segoe UI", 12),
            justify="left",
        ).pack(anchor="w", padx=36, pady=(70, 0))

        panel_formulario = tk.Frame(contenedor, bg=self.color_fondo)
        panel_formulario.pack(side="left", fill="both", expand=True, padx=70, pady=60)

        tk.Label(
            panel_formulario,
            text="Bienvenido",
            bg=self.color_fondo,
            fg=self.color_texto,
            font=("Segoe UI", 28, "bold"),
        ).pack(anchor="w")

        tk.Label(
            panel_formulario,
            text="Inicia sesion o crea una cuenta para organizar tu musica.",
            bg=self.color_fondo,
            fg=self.color_secundario,
            font=("Segoe UI", 12),
        ).pack(anchor="w", pady=(4, 24))

        notebook = ttk.Notebook(panel_formulario)
        notebook.pack(fill="both", expand=True)

        tab_login = tk.Frame(notebook, bg=self.color_fondo)
        tab_registro = tk.Frame(notebook, bg=self.color_fondo)
        notebook.add(tab_login, text="Iniciar sesion")
        notebook.add(tab_registro, text="Registrarse")

        self.crear_formulario_login(tab_login)
        self.crear_formulario_registro(tab_registro)

    def crear_formulario_login(self, padre):
        self.usuario_login = self.crear_entrada(padre, "Usuario")
        self.clave_login = self.crear_entrada(padre, "Clave", ocultar=True)
        self.crear_boton(padre, "Entrar", self.iniciar_sesion).pack(anchor="w", pady=18)

    def crear_formulario_registro(self, padre):
        self.usuario_registro = self.crear_entrada(padre, "Nuevo usuario")
        self.clave_registro = self.crear_entrada(padre, "Clave", ocultar=True)
        self.crear_boton(padre, "Crear cuenta", self.registrar_usuario).pack(anchor="w", pady=18)

    def crear_entrada(self, padre, texto, ocultar=False):
        self.crear_label(padre, texto, 10, True, self.color_secundario).pack(anchor="w", pady=(16, 5))
        entrada = tk.Entry(
            padre,
            show="*" if ocultar else "",
            bg=self.color_panel,
            fg=self.color_texto,
            insertbackground=self.color_texto,
            relief="flat",
            font=("Segoe UI", 12),
            width=34,
        )
        entrada.pack(anchor="w", ipady=8)
        return entrada

    def iniciar_sesion(self):
        nombre = self.usuario_login.get().strip()
        clave = self.clave_login.get().strip()

        usuario = self.biblioteca.autenticar(nombre, clave)
        if usuario:
            self.usuario_actual = usuario
            self.mostrar_aplicacion()
        else:
            messagebox.showerror("Error", "Usuario o clave incorrectos.")

    def registrar_usuario(self):
        nombre = self.usuario_registro.get().strip()
        clave = self.clave_registro.get().strip()

        if not nombre or not clave:
            messagebox.showwarning("Campos vacios", "Debe escribir usuario y clave.")
            return

        if self.biblioteca.registrar_usuario(nombre, clave):
            messagebox.showinfo("Registro", "Usuario creado correctamente.")
            self.usuario_registro.delete(0, tk.END)
            self.clave_registro.delete(0, tk.END)
        else:
            messagebox.showwarning("Registro", "Ese usuario ya existe.")

    def mostrar_aplicacion(self):
        self.limpiar_ventana()

        self.sidebar = tk.Frame(self.ventana, bg="#000000", width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.area_principal = tk.Frame(self.ventana, bg=self.color_fondo)
        self.area_principal.pack(side="left", fill="both", expand=True)

        tk.Label(
            self.sidebar,
            text="Mini Spotify",
            bg="#000000",
            fg=self.color_verde,
            font=("Segoe UI", 20, "bold"),
        ).pack(anchor="w", padx=20, pady=(25, 8))

        tk.Label(
            self.sidebar,
            text=f"Usuario: {self.usuario_actual.nombre_usuario}",
            bg="#000000",
            fg=self.color_secundario,
            font=("Segoe UI", 10),
        ).pack(anchor="w", padx=20, pady=(0, 22))

        opciones = [
            ("Inicio", self.mostrar_inicio),
            ("Canciones", self.mostrar_canciones),
            ("Playlists", self.mostrar_playlists),
            ("Favoritos", self.mostrar_favoritos),
        ]

        for texto, comando in opciones:
            tk.Button(
                self.sidebar,
                text=texto,
                command=comando,
                bg="#000000",
                fg=self.color_texto,
                activebackground=self.color_panel_claro,
                activeforeground=self.color_verde,
                relief="flat",
                font=("Segoe UI", 12, "bold"),
                anchor="w",
                padx=20,
                pady=10,
                cursor="hand2",
            ).pack(fill="x")

        tk.Frame(self.sidebar, bg="#000000").pack(fill="both", expand=True)
        self.crear_boton(self.sidebar, "Cerrar sesion", self.cerrar_sesion, "#ffffff").pack(
            fill="x", padx=18, pady=(0, 18)
        )

        self.reproductor = tk.Label(
            self.area_principal,
            text="No hay cancion reproduciendose",
            bg=self.color_panel_claro,
            fg=self.color_texto,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=18,
            pady=10,
        )
        self.reproductor.pack(side="bottom", fill="x")

        self.contenido = tk.Frame(self.area_principal, bg=self.color_fondo)
        self.contenido.pack(side="top", fill="both", expand=True)

        self.mostrar_inicio()

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    def crear_encabezado(self, titulo, subtitulo):
        tk.Label(
            self.contenido,
            text=titulo,
            bg=self.color_fondo,
            fg=self.color_texto,
            font=("Segoe UI", 26, "bold"),
        ).pack(anchor="w", padx=30, pady=(25, 4))

        tk.Label(
            self.contenido,
            text=subtitulo,
            bg=self.color_fondo,
            fg=self.color_secundario,
            font=("Segoe UI", 11),
        ).pack(anchor="w", padx=32, pady=(0, 18))

    def mostrar_inicio(self):
        self.limpiar_contenido()
        self.crear_encabezado("Inicio", "Resumen general de la cuenta y la biblioteca musical.")

        panel = tk.Frame(self.contenido, bg=self.color_fondo)
        panel.pack(fill="both", expand=True, padx=30, pady=10)

        datos = [
            ("Canciones disponibles", len(self.biblioteca.canciones)),
            ("Playlists creadas", len(self.usuario_actual.playlists)),
            ("Favoritos guardados", len(self.usuario_actual.favoritos)),
        ]

        for texto, numero in datos:
            tarjeta = tk.Frame(panel, bg=self.color_panel, padx=24, pady=22)
            tarjeta.pack(fill="x", pady=8)
            tk.Label(
                tarjeta,
                text=str(numero),
                bg=self.color_panel,
                fg=self.color_verde,
                font=("Segoe UI", 24, "bold"),
            ).pack(anchor="w")
            tk.Label(
                tarjeta,
                text=texto,
                bg=self.color_panel,
                fg=self.color_texto,
                font=("Segoe UI", 13),
            ).pack(anchor="w")

        acciones = tk.Frame(panel, bg=self.color_fondo)
        acciones.pack(anchor="w", pady=18)
        self.crear_boton(acciones, "Ver canciones", self.mostrar_canciones).pack(side="left", padx=(0, 10))
        self.crear_boton(acciones, "Crear playlist", self.mostrar_playlists, "#ffcc4d").pack(side="left")

    def mostrar_canciones(self):
        self.limpiar_contenido()
        self.crear_encabezado("Canciones", "Busca, escucha, marca favoritos y agrega canciones a tus playlists.")

        barra = tk.Frame(self.contenido, bg=self.color_fondo)
        barra.pack(fill="x", padx=30)

        self.busqueda = tk.Entry(
            barra,
            bg=self.color_panel,
            fg=self.color_texto,
            insertbackground=self.color_texto,
            relief="flat",
            font=("Segoe UI", 11),
        )
        self.busqueda.pack(side="left", fill="x", expand=True, ipady=8)
        self.busqueda.bind("<KeyRelease>", lambda evento: self.cargar_tabla_canciones())

        self.crear_boton(barra, "Limpiar", self.limpiar_busqueda, "#ffffff").pack(side="left", padx=10)

        self.tabla_canciones = self.crear_tabla_canciones(self.contenido)
        self.tabla_canciones.pack(fill="both", expand=True, padx=30, pady=16)

        acciones = tk.Frame(self.contenido, bg=self.color_fondo)
        acciones.pack(fill="x", padx=30, pady=(0, 20))
        self.crear_boton(acciones, "Escuchar", self.escuchar_cancion).pack(side="left", padx=(0, 10))
        self.crear_boton(acciones, "Agregar favorito", self.agregar_favorito, "#ffcc4d").pack(side="left", padx=(0, 10))
        self.crear_boton(acciones, "Agregar a playlist", self.abrir_agregar_playlist, "#ffffff").pack(side="left")

        self.cargar_tabla_canciones()

    def crear_tabla_canciones(self, padre):
        columnas = ("id", "titulo", "artista", "album", "duracion")
        tabla = ttk.Treeview(padre, columns=columnas, show="headings", selectmode="browse")
        tabla.heading("id", text="ID")
        tabla.heading("titulo", text="Titulo")
        tabla.heading("artista", text="Artista")
        tabla.heading("album", text="Album")
        tabla.heading("duracion", text="Duracion")
        tabla.column("id", width=50, anchor="center")
        tabla.column("titulo", width=210)
        tabla.column("artista", width=170)
        tabla.column("album", width=170)
        tabla.column("duracion", width=90, anchor="center")
        return tabla

    def cargar_tabla_canciones(self):
        texto = self.busqueda.get().strip() if hasattr(self, "busqueda") else ""
        canciones = self.biblioteca.buscar_canciones(texto) if texto else self.biblioteca.listar_canciones()

        for item in self.tabla_canciones.get_children():
            self.tabla_canciones.delete(item)

        for cancion in canciones:
            self.tabla_canciones.insert(
                "",
                tk.END,
                values=(cancion.id, cancion.titulo, cancion.artista, cancion.album, cancion.duracion),
            )

    def limpiar_busqueda(self):
        self.busqueda.delete(0, tk.END)
        self.cargar_tabla_canciones()

    def obtener_id_tabla(self, tabla):
        seleccion = tabla.selection()
        if not seleccion:
            messagebox.showwarning("Seleccion", "Debe seleccionar una cancion.")
            return None

        valores = tabla.item(seleccion[0], "values")
        return int(valores[0])

    def escuchar_cancion(self):
        id_cancion = self.obtener_id_tabla(self.tabla_canciones)
        if id_cancion is None:
            return

        cancion = self.biblioteca.obtener_cancion(id_cancion)
        self.cancion_actual = cancion
        self.reproductor.config(text=f"Reproduciendo: {cancion.titulo} - {cancion.artista}")

    def agregar_favorito(self):
        id_cancion = self.obtener_id_tabla(self.tabla_canciones)
        if id_cancion is None:
            return

        if self.usuario_actual.agregar_favorito(id_cancion):
            self.biblioteca.guardar_usuarios()
            messagebox.showinfo("Favoritos", "Cancion agregada a favoritos.")
        else:
            messagebox.showinfo("Favoritos", "La cancion ya estaba en favoritos.")

    def abrir_agregar_playlist(self):
        id_cancion = self.obtener_id_tabla(self.tabla_canciones)
        if id_cancion is None:
            return

        if not self.usuario_actual.playlists:
            messagebox.showwarning("Playlists", "Primero debe crear una playlist.")
            return

        ventana = tk.Toplevel(self.ventana)
        ventana.title("Agregar a playlist")
        ventana.geometry("360x220")
        ventana.configure(bg=self.color_fondo)
        ventana.grab_set()

        self.crear_label(ventana, "Seleccione una playlist", 14, True).pack(anchor="w", padx=22, pady=(22, 10))
        lista = tk.Listbox(
            ventana,
            bg=self.color_panel,
            fg=self.color_texto,
            selectbackground=self.color_verde,
            relief="flat",
            font=("Segoe UI", 11),
        )
        lista.pack(fill="both", expand=True, padx=22)

        for nombre in self.usuario_actual.playlists:
            lista.insert(tk.END, nombre)

        def guardar():
            seleccion = lista.curselection()
            if not seleccion:
                messagebox.showwarning("Playlists", "Seleccione una playlist.")
                return
            nombre_playlist = lista.get(seleccion[0])
            cancion = self.biblioteca.obtener_cancion(id_cancion)
            if self.usuario_actual.agregar_a_playlist(nombre_playlist, cancion):
                self.biblioteca.guardar_usuarios()
                messagebox.showinfo("Playlists", "Cancion agregada correctamente.")
                ventana.destroy()
            else:
                messagebox.showinfo("Playlists", "La cancion ya estaba en esa playlist.")

        self.crear_boton(ventana, "Agregar", guardar).pack(pady=14)

    def mostrar_playlists(self):
        self.limpiar_contenido()
        self.crear_encabezado("Playlists", "Crea listas y revisa las canciones guardadas en cada una.")

        crear = tk.Frame(self.contenido, bg=self.color_fondo)
        crear.pack(fill="x", padx=30)

        self.nombre_playlist = tk.Entry(
            crear,
            bg=self.color_panel,
            fg=self.color_texto,
            insertbackground=self.color_texto,
            relief="flat",
            font=("Segoe UI", 11),
        )
        self.nombre_playlist.pack(side="left", fill="x", expand=True, ipady=8)
        self.crear_boton(crear, "Crear playlist", self.crear_playlist).pack(side="left", padx=10)

        cuerpo = tk.Frame(self.contenido, bg=self.color_fondo)
        cuerpo.pack(fill="both", expand=True, padx=30, pady=18)

        izquierda = tk.Frame(cuerpo, bg=self.color_fondo)
        izquierda.pack(side="left", fill="y", padx=(0, 16))

        self.crear_label(izquierda, "Mis playlists", 12, True).pack(anchor="w", pady=(0, 8))
        self.lista_playlists = tk.Listbox(
            izquierda,
            bg=self.color_panel,
            fg=self.color_texto,
            selectbackground=self.color_verde,
            relief="flat",
            font=("Segoe UI", 11),
            width=28,
        )
        self.lista_playlists.pack(fill="y", expand=True)
        self.lista_playlists.bind("<<ListboxSelect>>", lambda evento: self.cargar_canciones_playlist())

        derecha = tk.Frame(cuerpo, bg=self.color_fondo)
        derecha.pack(side="left", fill="both", expand=True)

        self.crear_label(derecha, "Canciones de la playlist", 12, True).pack(anchor="w", pady=(0, 8))
        self.lista_canciones_playlist = tk.Listbox(
            derecha,
            bg=self.color_panel,
            fg=self.color_texto,
            selectbackground=self.color_verde,
            relief="flat",
            font=("Segoe UI", 11),
        )
        self.lista_canciones_playlist.pack(fill="both", expand=True)

        acciones = tk.Frame(derecha, bg=self.color_fondo)
        acciones.pack(fill="x", pady=12)
        self.crear_boton(acciones, "Quitar cancion", self.quitar_cancion_playlist, "#ffffff").pack(side="left")

        self.cargar_playlists()

    def crear_playlist(self):
        nombre = self.nombre_playlist.get().strip()
        if not nombre:
            messagebox.showwarning("Playlist", "Debe escribir un nombre.")
            return

        if self.usuario_actual.crear_playlist(nombre):
            self.biblioteca.guardar_usuarios()
            self.nombre_playlist.delete(0, tk.END)
            self.cargar_playlists()
            messagebox.showinfo("Playlist", "Playlist creada.")
        else:
            messagebox.showinfo("Playlist", "Ya existe una playlist con ese nombre.")

    def cargar_playlists(self):
        self.lista_playlists.delete(0, tk.END)
        for nombre in self.usuario_actual.playlists:
            self.lista_playlists.insert(tk.END, nombre)
        self.lista_canciones_playlist.delete(0, tk.END)

    def cargar_canciones_playlist(self):
        self.lista_canciones_playlist.delete(0, tk.END)
        seleccion = self.lista_playlists.curselection()
        if not seleccion:
            return

        nombre = self.lista_playlists.get(seleccion[0])
        playlist = self.usuario_actual.playlists[nombre]

        if playlist.esta_vacia():
            self.lista_canciones_playlist.insert(tk.END, "Esta playlist no tiene canciones.")
            return

        for cancion in playlist.canciones:
            self.lista_canciones_playlist.insert(tk.END, f"{cancion.id}. {cancion.titulo} - {cancion.artista}")

    def quitar_cancion_playlist(self):
        seleccion_playlist = self.lista_playlists.curselection()
        seleccion_cancion = self.lista_canciones_playlist.curselection()

        if not seleccion_playlist or not seleccion_cancion:
            messagebox.showwarning("Playlist", "Seleccione una playlist y una cancion.")
            return

        nombre = self.lista_playlists.get(seleccion_playlist[0])
        texto_cancion = self.lista_canciones_playlist.get(seleccion_cancion[0])
        if "." not in texto_cancion:
            return

        id_cancion = int(texto_cancion.split(".", 1)[0])
        if self.usuario_actual.playlists[nombre].eliminar_cancion(id_cancion):
            self.biblioteca.guardar_usuarios()
            self.cargar_canciones_playlist()
            messagebox.showinfo("Playlist", "Cancion eliminada de la playlist.")

    def mostrar_favoritos(self):
        self.limpiar_contenido()
        self.crear_encabezado("Favoritos", "Canciones que guardaste para encontrarlas mas rapido.")

        self.tabla_favoritos = self.crear_tabla_canciones(self.contenido)
        self.tabla_favoritos.pack(fill="both", expand=True, padx=30, pady=16)

        acciones = tk.Frame(self.contenido, bg=self.color_fondo)
        acciones.pack(fill="x", padx=30, pady=(0, 20))
        self.crear_boton(acciones, "Escuchar", self.escuchar_favorito).pack(side="left", padx=(0, 10))
        self.crear_boton(acciones, "Quitar favorito", self.quitar_favorito, "#ffffff").pack(side="left")

        self.cargar_favoritos()

    def cargar_favoritos(self):
        for item in self.tabla_favoritos.get_children():
            self.tabla_favoritos.delete(item)

        for id_cancion in self.usuario_actual.favoritos:
            cancion = self.biblioteca.obtener_cancion(id_cancion)
            if cancion:
                self.tabla_favoritos.insert(
                    "",
                    tk.END,
                    values=(cancion.id, cancion.titulo, cancion.artista, cancion.album, cancion.duracion),
                )

    def escuchar_favorito(self):
        id_cancion = self.obtener_id_tabla(self.tabla_favoritos)
        if id_cancion is None:
            return

        cancion = self.biblioteca.obtener_cancion(id_cancion)
        self.cancion_actual = cancion
        self.reproductor.config(text=f"Reproduciendo: {cancion.titulo} - {cancion.artista}")

    def quitar_favorito(self):
        id_cancion = self.obtener_id_tabla(self.tabla_favoritos)
        if id_cancion is None:
            return

        if self.usuario_actual.quitar_favorito(id_cancion):
            self.biblioteca.guardar_usuarios()
            self.cargar_favoritos()
            messagebox.showinfo("Favoritos", "Cancion eliminada de favoritos.")

    def cerrar_sesion(self):
        self.usuario_actual = None
        self.cancion_actual = None
        self.mostrar_login()
