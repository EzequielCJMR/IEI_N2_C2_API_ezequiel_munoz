"""Operaciones de negocio para el recurso users."""

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)


def get_users():
    return obtener_recursos("users")


def get_user_by_id(user_id):
    return obtener_recurso_por_id("users", user_id)


def post_user(name, username, email, address, phone, website, company):
    return crear_recurso(
        "users",
        {
            "name": name,
            "username": username,
            "email": email,
            "address": address,
            "phone": phone,
            "website": website,
            "company": company,
        },
    )


def update_user(user_id, name, username, email, address, phone, website, company):
    return actualizar_recurso(
        "users",
        user_id,
        {
            "name": name,
            "username": username,
            "email": email,
            "address": address,
            "phone": phone,
            "website": website,
            "company": company,
        },
    )


def delete_user(user_id):
    return eliminar_recurso("users", user_id)
