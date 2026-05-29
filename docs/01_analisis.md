# Analisis del proyecto

## Nombre del proyecto

Mini Spotify en Python

## Descripcion general

Este proyecto consiste en una aplicacion con interfaz grafica inspirada en Spotify. El usuario puede registrarse, iniciar sesion, ver canciones, buscar musica, crear playlists y guardar canciones favoritas.

La idea principal del proyecto es demostrar el uso de Programacion Orientada a Objetos y el manejo de archivos en Python de una forma sencilla y entendible.

## Problema a resolver

Se quiere simular una plataforma de musica donde cada usuario pueda organizar sus canciones en playlists y favoritos, sin perder la informacion cuando se cierre el programa.

## Objetivo general

Desarrollar una aplicacion en Python inspirada en Spotify que use clases y archivos para administrar usuarios, canciones y playlists.

## Objetivos especificos

- Aplicar clases y objetos en un caso real
- Separar responsabilidades en diferentes archivos
- Guardar y cargar informacion desde archivos JSON
- Permitir que el usuario interactue con la aplicacion desde una interfaz grafica
- Organizar el proyecto como un repositorio claro y entendible

## Requerimientos funcionales

- El sistema debe permitir registrar usuarios
- El sistema debe permitir iniciar sesion
- El sistema debe mostrar las canciones disponibles
- El sistema debe permitir buscar canciones por titulo, artista o album
- El sistema debe permitir crear playlists
- El sistema debe permitir agregar canciones a una playlist
- El sistema debe permitir marcar canciones como favoritas
- El sistema debe guardar la informacion de usuarios en archivos
- El sistema debe mostrar una interfaz para navegar entre inicio, canciones, playlists y favoritos

## Requerimientos no funcionales

- El programa debe ser facil de entender
- El codigo debe estar organizado por clases
- La solucion debe funcionar con una interfaz grafica sencilla
- Los datos deben mantenerse aun despues de cerrar el programa

## Justificacion de POO

Se uso POO porque el problema tiene entidades claras:

- Cancion
- Usuario
- Playlist
- Biblioteca
- Gestor de archivos
- Interfaz grafica

Cada clase tiene una responsabilidad especifica y eso ayuda a que el codigo sea mas ordenado, reutilizable y facil de mantener.

## Justificacion del manejo de archivos

Se uso JSON porque es un formato sencillo para guardar listas y diccionarios en Python. En este proyecto se guardan:

- Los usuarios registrados
- Sus playlists
- Sus canciones favoritas

Gracias a esto, al volver a ejecutar el programa, la informacion sigue disponible.

## Resultado esperado

Se espera una aplicacion sencilla pero funcional, con una estructura clara, donde se vean aplicados los conceptos vistos en clase durante el semestre.
