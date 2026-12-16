"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_posts, get_post_by_id, post_posts, update_post, delete_post


def _solicitar_entero(mensaje, minimo, maximo):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f'El valor debe estar entre {minimo} y {maximo}.')


def _solicitar_id_post():
    """Solicita un ID de publicación dentro del rango disponible."""
    return _solicitar_entero('Ingrese ID de la publicación [1-100]: ', 1, 100)


def _solicitar_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print('Este campo es obligatorio.')


def obtener_posts():
    """Consulta las publicaciones en negocio y las muestra en una tabla."""
    tabla_posts = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_posts = get_posts(tabla_posts)

    if len(tabla_posts.rows) > 0:
        print(tabla_posts)


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    id_post = _solicitar_id_post()
    post = get_post_by_id(id_post)
    if post is None:
        return

    _mostrar_post(post)


def _mostrar_post(post):
    tabla_post = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_post.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla_post.max_width = {
        'Id': 10,
        'Id Usuario': 10,
        'Título': 40,
        'Contenido': 60,
    }
    tabla_post.add_row([
        post.get('id', ''),
        post.get('userId', ''),
        post.get('title', ''),
        post.get('body', ''),
    ])
    print(tabla_post)


def crear_post():
    """Solicita los datos requeridos y crea una publicación."""
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = _solicitar_texto('Título de la Publicación: ')
    contenido = _solicitar_texto('Contenido de la Publicación: ')
    
    resultado = post_posts(id_usuario, titulo, contenido)
    if resultado is not None:
        print('Publicación creada con éxito:')
        if resultado:
            _mostrar_post(resultado)


def actualizar_post():
    """Solicita los datos de una publicación y actualiza sus campos."""
    id_post = _solicitar_id_post()
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = _solicitar_texto('Nuevo título de la Publicación: ')
    contenido = _solicitar_texto('Nuevo contenido de la Publicación: ')

    resultado = update_post(id_post, id_usuario, titulo, contenido)
    if resultado is not None:
        print('Publicación actualizada con éxito:')
        if resultado:
            _mostrar_post(resultado)


def eliminar_post():
    """Solicita el ID de una publicación y la elimina."""
    id_post = _solicitar_id_post()
    delete_post(id_post)