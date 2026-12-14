"""Operaciones de negocio para el recurso todos."""

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)


def get_todos():
    return obtener_recursos("todos")


def get_todo_by_id(todo_id):
    return obtener_recurso_por_id("todos", todo_id)


def post_todo(user_id, title, completed):
    return crear_recurso(
        "todos", {"userId": user_id, "title": title, "completed": completed}
    )


def update_todo(todo_id, user_id, title, completed):
    return actualizar_recurso(
        "todos",
        todo_id,
        {"userId": user_id, "title": title, "completed": completed},
    )


def delete_todo(todo_id):
    return eliminar_recurso("todos", todo_id)
