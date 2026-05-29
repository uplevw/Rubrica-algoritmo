# Proyecto final - Mini Spotify en Python

Este proyecto simula una aplicacion de musica inspirada en Spotify, pero desarrollada para una materia de Algoritmo 1 con enfoque en Programacion Orientada a Objetos, manejo de archivos en Python e interfaz grafica.

La aplicacion tiene una interfaz grafica hecha con `tkinter` y permite:

- Registrar usuarios
- Iniciar sesion
- Ver canciones disponibles
- Buscar canciones
- Crear playlists
- Agregar canciones a playlists
- Marcar canciones como favoritas
- Simular la reproduccion de canciones
- Guardar la informacion en archivos JSON

## Objetivo del proyecto

Desarrollar una aplicacion sencilla con interfaz grafica donde se apliquen clases, objetos, encapsulamiento, composicion entre clases y persistencia de datos en archivos.

## Estructura del repositorio

```text
mini-spotify/
|-- data/
|   |-- canciones.json
|   |-- usuarios.json
|-- docs/
|   |-- 01_analisis.md
|   |-- 02_diagramas.md
|   |-- 03_sustentacion_resumida.md
|   |-- 04_subir_a_github.md
|-- src/
|   |-- app_spotify.py
|   |-- biblioteca.py
|   |-- cancion.py
|   |-- gestor_archivos.py
|   |-- interfaz_spotify.py
|   |-- playlist.py
|   |-- usuario.py
|-- main.py
|-- main_consola.py
|-- README.md
|-- .gitignore
```


## Tecnologias usadas

- Python 3
- Tkinter
- Archivos JSON
- Programacion Orientada a Objetos
- Diagramas en Mermaid para GitHub

## Conceptos de POO aplicados

- Clase y objeto
- Encapsulamiento
- Composicion
- Responsabilidad por clases
- Reutilizacion de metodos

## Flujo general de la aplicacion

```mermaid
flowchart TD
    A[Inicio] --> B[Cargar archivos JSON]
    B --> C[Ventana de login y registro]
    C --> D[Registrar usuario]
    C --> E[Iniciar sesion]
    D --> C
    E --> F[Pantalla principal]
    F --> G[Inicio]
    F --> H[Canciones]
    F --> I[Playlists]
    F --> J[Favoritos]
    H --> K[Buscar cancion]
    H --> L[Escuchar]
    H --> M[Agregar favorito]
    H --> N[Agregar a playlist]
    I --> O[Crear playlist]
    I --> P[Quitar cancion de playlist]
    J --> Q[Escuchar favorito]
    J --> R[Quitar favorito]
    F --> S[Cerrar sesion]
    S --> C
```

## Nota

El proyecto esta hecho con una logica simple y clara, pensando en el nivel de un estudiante de segundo semestre. No busca ser una copia real de Spotify, sino una simulacion academica para demostrar conceptos de POO y archivos.
