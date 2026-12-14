"""Operaciones de negocio para el recurso albums."""

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)


def get_albums():
    return obtener_recursos("albums")


def get_album_by_id(album_id):
    return obtener_recurso_por_id("albums", album_id)


def post_album(user_id, title):
    return crear_recurso("albums", {"userId": user_id, "title": title})


def update_album(album_id, user_id, title):
    return actualizar_recurso(
        "albums", album_id, {"userId": user_id, "title": title}
    )


def delete_album(album_id):
    return eliminar_recurso("albums", album_id)
