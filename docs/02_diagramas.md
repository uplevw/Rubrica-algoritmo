# Diagramas del proyecto

## 1. Flujo de la aplicacion

```mermaid
flowchart TD
    A[Inicio del programa] --> B[Cargar canciones y usuarios desde archivos]
    B --> C[Mostrar ventana de login y registro]
    C --> D[Registrar usuario]
    C --> E[Iniciar sesion]
    D --> R[Guardar usuario en archivo]
    R --> C

    E --> F{Credenciales correctas?}
    F -- No --> C
    F -- Si --> G[Mostrar aplicacion principal]

    G --> H[Inicio]
    G --> I[Canciones]
    G --> J[Playlists]
    G --> K[Favoritos]
    G --> L[Cerrar sesion]

    I --> M[Buscar canciones]
    I --> N[Escuchar cancion]
    I --> O[Agregar a favoritos]
    I --> P[Agregar a playlist]

    J --> Q[Crear playlist]
    J --> S[Ver canciones de playlist]
    J --> T[Quitar cancion de playlist]

    K --> U[Escuchar favorito]
    K --> V[Quitar favorito]

    O --> W[Guardar cambios]
    P --> W
    Q --> W
    T --> W
    V --> W
    W --> G
    L --> C
```

## 2. Diagrama de clases

```mermaid
classDiagram
    class Cancion {
        +int id
        +str titulo
        +str artista
        +str album
        +str duracion
        +mostrar_info()
        +to_dict()
    }

    class Playlist {
        +str nombre
        +list canciones
        +agregar_cancion(cancion)
        +eliminar_cancion(id_cancion)
        +mostrar_canciones()
        +to_dict()
    }

    class Usuario {
        +str nombre_usuario
        +str clave
        +dict playlists
        +list favoritos
        +crear_playlist(nombre)
        +agregar_a_playlist(nombre, cancion)
        +agregar_favorito(id_cancion)
        +quitar_favorito(id_cancion)
        +to_dict()
    }

    class GestorArchivos {
        +cargar_json(ruta, valor_por_defecto)
        +guardar_json(ruta, datos)
    }

    class Biblioteca {
        +dict canciones
        +dict usuarios
        +cargar_datos()
        +guardar_usuarios()
        +registrar_usuario(nombre, clave)
        +autenticar(nombre, clave)
        +listar_canciones()
        +buscar_canciones(texto)
        +obtener_cancion(id_cancion)
    }

    class AppSpotify {
        +usuario_actual
        +ejecutar()
        +menu_principal()
        +menu_usuario()
    }

    class InterfazSpotify {
        +usuario_actual
        +ejecutar()
        +mostrar_login()
        +mostrar_aplicacion()
        +mostrar_canciones()
        +mostrar_playlists()
        +mostrar_favoritos()
    }

    Usuario --> Playlist : tiene
    Playlist --> Cancion : contiene
    Biblioteca --> Usuario : administra
    Biblioteca --> Cancion : administra
    Biblioteca --> GestorArchivos : usa
    AppSpotify --> Biblioteca : usa
    InterfazSpotify --> Biblioteca : usa
```

## 3. Explicacion corta del flujo

El programa inicia cargando las canciones y los usuarios desde archivos JSON. Luego muestra una ventana de login y registro.

Cuando el usuario inicia sesion, entra a la pantalla principal. Desde ahi puede navegar entre inicio, canciones, playlists y favoritos. Cada vez que hace un cambio importante, el sistema guarda la informacion en archivo para no perder datos.
