"""Operaciones HTTP compartidas para los recursos de JSONPlaceholder."""

import requests

from auxiliares.urls import (
    albums_url,
    comments_url,
    photos_url,
    todos_url,
    users_url,
)

_URLS = {
    "comments": comments_url,
    "albums": albums_url,
    "photos": photos_url,
    "todos": todos_url,
    "users": users_url,
}


def _solicitar(metodo, recurso, resource_id=None, datos=None):
    """Envía una solicitud y devuelve su respuesta solo si fue exitosa."""
    url = _URLS[recurso]
    if resource_id is not None:
        url = f"{url}/{resource_id}"

    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=10)
    except requests.RequestException as error:
        print(f"No se pudo conectar con la API para {recurso}: {error}")
        return None

    if not 200 <= respuesta.status_code < 300:
        detalle = respuesta.reason or "respuesta no exitosa"
        print(
            f"Error de la API al ejecutar {metodo} en {recurso}: "
            f"HTTP {respuesta.status_code} ({detalle})."
        )
        return None

    return respuesta


def obtener_recursos(recurso):
    """Obtiene todos los objetos del recurso indicado."""
    respuesta = _solicitar("GET", recurso)
    if respuesta is None:
        return None
    if not respuesta.content:
        return []

    try:
        datos = respuesta.json()
    except ValueError:
        print(f"La API devolvió JSON inválido para {recurso}.")
        return None

    if not isinstance(datos, list):
        print(f"La respuesta de {recurso} no contiene una lista de objetos.")
        return None
    return datos


def obtener_recurso_por_id(recurso, resource_id):
    """Obtiene un objeto del recurso indicado por su ID."""
    respuesta = _solicitar("GET", recurso, resource_id)
    if respuesta is None:
        return None
    if not respuesta.content:
        print(
            f"La API respondió correctamente, pero no devolvió el objeto "
            f"{resource_id} de {recurso}."
        )
        return None

    try:
        datos = respuesta.json()
    except ValueError:
        print(f"La API devolvió JSON inválido para {recurso} {resource_id}.")
        return None

    if not isinstance(datos, dict) or not datos:
        print(f"La API no devolvió el objeto {resource_id} de {recurso}.")
        return None
    return datos


def crear_recurso(recurso, datos):
    """Crea un objeto y devuelve la respuesta JSON de la API."""
    respuesta = _solicitar("POST", recurso, datos=datos)
    if respuesta is None:
        return None
    return _leer_respuesta(recurso, respuesta, "crear")


def actualizar_recurso(recurso, resource_id, datos):
    """Actualiza un objeto y devuelve la respuesta JSON de la API."""
    respuesta = _solicitar("PUT", recurso, resource_id, datos)
    if respuesta is None:
        return None
    return _leer_respuesta(recurso, respuesta, "actualizar")


def eliminar_recurso(recurso, resource_id):
    """Elimina un objeto y devuelve si la API respondió con éxito."""
    respuesta = _solicitar("DELETE", recurso, resource_id)
    return respuesta is not None


def _leer_respuesta(recurso, respuesta, operacion):
    """Lee la respuesta JSON de una operación de escritura si existe."""
    if not respuesta.content:
        return {}
    try:
        return respuesta.json()
    except ValueError:
        print(
            f"La API aceptó la operación sobre {recurso}, pero devolvió "
            f"JSON inválido al {operacion}; no se pudo mostrar el resultado."
        )
        return None
