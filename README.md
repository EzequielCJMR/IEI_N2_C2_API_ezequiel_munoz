# Cliente de JSONPlaceholder

Aplicación de consola desarrollada en Python para consultar y practicar operaciones CRUD con los recursos de la API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## Integrantes

- Ezequiel Muñoz
- Benjamin Carmona

## Funcionalidades

El menú permite trabajar con `posts`, `comments`, `albums`, `photos`, `todos` y `users`. Cada recurso ofrece:

- GET para consultar la colección completa.
- GET por ID para consultar un elemento.
- POST para enviar un elemento nuevo.
- PUT para enviar una actualización.
- DELETE para enviar una eliminación.

Los cambios enviados con POST, PUT y DELETE son demostrativos: JSONPlaceholder devuelve respuestas de ejemplo y no guarda los cambios permanentemente. La aplicación no utiliza una base de datos propia.

## Datos por recurso

| Recurso | Campos usados |
| --- | --- |
| `posts` | `userId`, `title`, `body` |
| `comments` | `postId`, `name`, `email`, `body` |
| `albums` | `userId`, `title` |
| `photos` | `albumId`, `title`, `url`, `thumbnailUrl` |
| `todos` | `userId`, `title`, `completed` |
| `users` | `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

`completed` se envía como booleano. En `users`, `address` y `company` se envían como objetos JSON.

## Organización del proyecto

- `auxiliares/`: URLs y opciones generales.
- `negocio/`: solicitudes HTTP y operaciones de cada recurso.
- `presentación/`: menús, entradas del usuario y presentación de resultados.
- `main.py`: inicio de la aplicación.

## Requisitos y ejecución

Se requiere Python y los paquetes `requests` y `prettytable`:

```bash
python -m pip install requests prettytable
python main.py
```
