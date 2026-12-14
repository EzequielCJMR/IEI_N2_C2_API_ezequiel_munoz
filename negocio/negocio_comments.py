"""Operaciones de negocio para el recurso comments."""

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)


def get_comments():
    return obtener_recursos("comments")


def get_comment_by_id(comment_id):
    return obtener_recurso_por_id("comments", comment_id)


def post_comment(post_id, name, email, body):
    return crear_recurso(
        "comments",
        {"postId": post_id, "name": name, "email": email, "body": body},
    )


def update_comment(comment_id, post_id, name, email, body):
    return actualizar_recurso(
        "comments",
        comment_id,
        {"postId": post_id, "name": name, "email": email, "body": body},
    )


def delete_comment(comment_id):
    return eliminar_recurso("comments", comment_id)
