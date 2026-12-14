"""Operaciones de negocio para el recurso photos."""

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)


def get_photos():
    return obtener_recursos("photos")


def get_photo_by_id(photo_id):
    return obtener_recurso_por_id("photos", photo_id)


def post_photo(album_id, title, url, thumbnail_url):
    return crear_recurso(
        "photos",
        {
            "albumId": album_id,
            "title": title,
            "url": url,
            "thumbnailUrl": thumbnail_url,
        },
    )


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    return actualizar_recurso(
        "photos",
        photo_id,
        {
            "albumId": album_id,
            "title": title,
            "url": url,
            "thumbnailUrl": thumbnail_url,
        },
    )


def delete_photo(photo_id):
    return eliminar_recurso("photos", photo_id)
