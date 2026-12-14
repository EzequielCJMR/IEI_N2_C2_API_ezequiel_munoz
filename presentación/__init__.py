"""Funciones de presentación e interacción con el usuario."""

from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)

from presentación.menu_api import menu_principal
from presentación.presentacion_recursos import operar_recurso
from presentación.presentacion_comments import menu_comments
from presentación.presentacion_albums import menu_albums
from presentación.presentacion_photos import menu_photos
from presentación.presentacion_todos import menu_todos
from presentación.presentacion_users import menu_users