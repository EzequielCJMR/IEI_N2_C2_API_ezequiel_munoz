"""Operaciones de negocio para comunicarse con JSONPlaceholder."""

from negocio.negocio_posts import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post
)

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)

from negocio.negocio_comments import (
    get_comments,
    get_comment_by_id,
    post_comment,
    update_comment,
    delete_comment,
)
from negocio.negocio_albums import (
    get_albums,
    get_album_by_id,
    post_album,
    update_album,
    delete_album,
)
from negocio.negocio_photos import (
    get_photos,
    get_photo_by_id,
    post_photo,
    update_photo,
    delete_photo,
)
from negocio.negocio_todos import (
    get_todos,
    get_todo_by_id,
    post_todo,
    update_todo,
    delete_todo,
)
from negocio.negocio_users import (
    get_users,
    get_user_by_id,
    post_user,
    update_user,
    delete_user,
)