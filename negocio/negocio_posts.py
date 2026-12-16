"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import posts_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _solicitar(metodo, url, datos=None):
    """Envía una solicitud HTTP y reporta errores de conexión o respuesta."""
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=10)
    except requests.RequestException as error:
        print(f"No se pudo conectar con la API de posts: {error}")
        return None

    if not _respuesta_exitosa(respuesta):
        detalle = respuesta.reason or "respuesta no exitosa"
        print(
            f"Error de la API al ejecutar {metodo} en posts: "
            f"HTTP {respuesta.status_code} ({detalle})."
        )
        return None
    return respuesta


def get_posts(tabla:PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""
    respuesta = _solicitar("GET", posts_url)
    if respuesta is None:
        return tabla

    if respuesta.content:
        try:
            publicaciones = respuesta.json()
        except ValueError:
            print("La API devolvió JSON inválido para posts.")
            return tabla

        if not isinstance(publicaciones, list):
            print("La respuesta de posts no contiene una lista de publicaciones.")
            return tabla

        tabla.field_names = ['Id','Id Usuario','Título','Contenido']
        tabla.max_width = {
            'Id':10,
            'Id Usuario':10,
            'Título':30,
            'Contenido':100
        }
        for post in publicaciones:
            if not isinstance(post, dict):
                print("La API devolvió una publicación con formato inválido.")
                return tabla
            tabla.add_row([
                post.get('id', ''),
                post.get('userId', ''),
                post.get('title', ''),
                post.get('body', ''),
            ])
    else:
        print('La API no devolvió publicaciones.')

    return tabla


def get_post_by_id(post_id):
    """Obtiene y devuelve una publicación por su ID."""
    respuesta = _solicitar("GET", f'{posts_url}/{post_id}')
    if respuesta is None:
        return None

    if respuesta.content:
        try:
            post = respuesta.json()
        except ValueError:
            print(f"La API devolvió JSON inválido para la publicación {post_id}.")
            return None
        if isinstance(post, dict) and post:
            return post
        print(f'La API no devolvió la publicación {post_id}.')
    else:
        print(f'La API no devolvió la publicación {post_id}.')

    return None


def post_posts(userId, title, body):
    """Crea una publicación asociada al usuario indicado."""
    post = {
        'userId':userId,
        'title':title,
        'body':body
    }
    respuesta = _solicitar("POST", posts_url, post)

    if respuesta is not None:
        return _leer_respuesta(respuesta, 'crear')
    return None

def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicación existente."""
    post = {
        'userId':user_id,
        'title':title,
        'body':body
    }
    respuesta = _solicitar("PUT", f'{posts_url}/{post_id}', post)

    if respuesta is not None:
        return _leer_respuesta(respuesta, 'actualizar')
    return None


def _leer_respuesta(respuesta, operacion):
    if not respuesta.content:
        return {}
    try:
        return respuesta.json()
    except ValueError:
        print(
            f"La API aceptó la operación al {operacion}, pero devolvió "
            "JSON inválido; no se pudo mostrar el resultado."
        )
        return None

def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""
    respuesta = _solicitar("DELETE", f'{posts_url}/{post_id}')

    if respuesta is not None:
        print(f'Publicación {post_id} eliminada con éxito.')
        return True
    return False

