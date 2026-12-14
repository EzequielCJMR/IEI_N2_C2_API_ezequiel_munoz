"""Interfaz común para los recursos distintos de posts."""

import json

from prettytable import HRuleStyle, PrettyTable

from negocio.negocio_recursos import (
    actualizar_recurso,
    crear_recurso,
    eliminar_recurso,
    obtener_recurso_por_id,
    obtener_recursos,
)

_RECURSOS = {
    "comments": {
        "id_max": 500,
        "campos": [
            ("postId", "ID de publicación", "entero", 1, 100),
            ("name", "Nombre", "texto"),
            ("email", "Correo electrónico", "texto"),
            ("body", "Comentario", "texto"),
        ],
        "columnas": [
            ("postId", "ID Publicación"),
            ("id", "ID"),
            ("name", "Nombre"),
            ("email", "Correo"),
            ("body", "Comentario"),
        ],
        "nombre": "comentario",
    },
    "albums": {
        "id_max": 100,
        "campos": [
            ("userId", "ID de usuario", "entero", 1, 10),
            ("title", "Título", "texto"),
        ],
        "columnas": [("userId", "ID Usuario"), ("id", "ID"), ("title", "Título")],
        "nombre": "álbum",
    },
    "photos": {
        "id_max": 5000,
        "campos": [
            ("albumId", "ID de álbum", "entero", 1, 100),
            ("title", "Título", "texto"),
            ("url", "URL de la foto", "texto"),
            ("thumbnailUrl", "URL de miniatura", "texto"),
        ],
        "columnas": [
            ("albumId", "ID Álbum"),
            ("id", "ID"),
            ("title", "Título"),
            ("url", "URL"),
            ("thumbnailUrl", "Miniatura"),
        ],
        "nombre": "foto",
    },
    "todos": {
        "id_max": 200,
        "campos": [
            ("userId", "ID de usuario", "entero", 1, 10),
            ("title", "Título", "texto"),
            ("completed", "¿Completada? (sí/no)", "booleano"),
        ],
        "columnas": [
            ("userId", "ID Usuario"),
            ("id", "ID"),
            ("title", "Título"),
            ("completed", "Completada"),
        ],
        "nombre": "tarea",
    },
    "users": {
        "id_max": 10,
        "campos": [
            ("name", "Nombre", "texto"),
            ("username", "Nombre de usuario", "texto"),
            ("email", "Correo electrónico", "texto"),
            ("address", "Dirección (objeto JSON)", "objeto"),
            ("phone", "Teléfono", "texto"),
            ("website", "Sitio web", "texto"),
            ("company", "Empresa (objeto JSON)", "objeto"),
        ],
        "columnas": [
            ("id", "ID"),
            ("name", "Nombre"),
            ("username", "Usuario"),
            ("email", "Correo"),
            ("address", "Dirección"),
            ("phone", "Teléfono"),
            ("website", "Sitio web"),
            ("company", "Empresa"),
        ],
        "nombre": "usuario",
    },
}


def _solicitar_entero(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"El valor debe estar entre {minimo} y {maximo}.")


def _solicitar_id(recurso):
    maximo = _RECURSOS[recurso]["id_max"]
    return _solicitar_entero(f"Ingrese ID de {recurso} [1-{maximo}]: ", 1, maximo)


def _solicitar_datos(recurso):
    datos = {}
    for campo in _RECURSOS[recurso]["campos"]:
        clave, etiqueta, tipo = campo[:3]
        if tipo == "entero":
            datos[clave] = _solicitar_entero(
                f"{etiqueta} [{campo[3]}-{campo[4]}]: ", campo[3], campo[4]
            )
        elif tipo == "booleano":
            while True:
                valor = input(f"{etiqueta}: ").strip().lower()
                if valor in ("s", "si", "sí", "true", "1"):
                    datos[clave] = True
                    break
                if valor in ("n", "no", "false", "0"):
                    datos[clave] = False
                    break
                print("Ingrese sí o no.")
        elif tipo == "objeto":
            while True:
                try:
                    valor = json.loads(input(f"{etiqueta}: "))
                except ValueError:
                    print("Ingrese un objeto JSON válido.")
                    continue
                if isinstance(valor, dict):
                    datos[clave] = valor
                    break
                print("El valor debe ser un objeto JSON.")
        else:
            while True:
                valor = input(f"{etiqueta}: ").strip()
                if valor:
                    datos[clave] = valor
                    break
                print("Este campo es obligatorio.")
    return datos


def _formatear_valor(valor):
    if isinstance(valor, dict):
        partes = [
            f"{clave}: {_formatear_valor(contenido)}"
            for clave, contenido in valor.items()
        ]
        return "{" + ", ".join(partes) + "}"
    if isinstance(valor, list):
        return "[" + ", ".join(_formatear_valor(elemento) for elemento in valor) + "]"
    if isinstance(valor, bool):
        return "sí" if valor else "no"
    if valor is None:
        return "nulo"
    return str(valor)


def _imprimir_detalle(valor, nivel=1):
    sangria = "  " * nivel
    if isinstance(valor, dict):
        for clave, contenido in valor.items():
            if isinstance(contenido, (dict, list)):
                print(f"{sangria}{clave}:")
                if contenido:
                    _imprimir_detalle(contenido, nivel + 1)
                else:
                    print(f"{sangria}  (sin datos)")
            else:
                print(f"{sangria}{clave}: {_formatear_valor(contenido)}")
    elif isinstance(valor, list):
        for elemento in valor:
            if isinstance(elemento, (dict, list)):
                print(f"{sangria}-")
                _imprimir_detalle(elemento, nivel + 1)
            else:
                print(f"{sangria}- {_formatear_valor(elemento)}")
    else:
        print(f"{sangria}{_formatear_valor(valor)}")


def _mostrar(recurso, objetos):
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    configuracion = _RECURSOS[recurso]
    tabla.field_names = [etiqueta for _, etiqueta in configuracion["columnas"]]
    tabla.max_width = {etiqueta: 40 for _, etiqueta in configuracion["columnas"]}
    for objeto in objetos:
        fila = []
        for campo, _ in configuracion["columnas"]:
            valor = objeto.get(campo, "")
            if isinstance(valor, (dict, list)):
                valor = _formatear_valor(valor)
            fila.append(valor)
        tabla.add_row(fila)
    print(tabla)


def _mostrar_ficha(recurso, objeto):
    configuracion = _RECURSOS[recurso]
    print(f"\n=== {configuracion['nombre'].capitalize()} ===")
    for campo, etiqueta in configuracion["columnas"]:
        valor = objeto.get(campo, "")
        if isinstance(valor, (dict, list)):
            print(f"{etiqueta}:")
            if valor:
                _imprimir_detalle(valor)
            else:
                print("  (sin datos)")
        else:
            print(f"{etiqueta}: {_formatear_valor(valor)}")


def operar_recurso(recurso):
    """Muestra el submenú CRUD y ejecuta la operación seleccionada."""
    acciones = {
        "1": ("GET (todos)", lambda: _obtener_todos(recurso)),
        "2": ("GET por ID", lambda: _obtener_por_id(recurso)),
        "3": ("POST", lambda: _crear(recurso)),
        "4": ("PUT", lambda: _actualizar(recurso)),
        "5": ("DELETE", lambda: _eliminar(recurso)),
    }

    while True:
        print(f"\n=== Operaciones de {recurso} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def _obtener_todos(recurso):
    objetos = obtener_recursos(recurso)
    if objetos is None:
        return
    if objetos:
        _mostrar(recurso, objetos)
    else:
        print(f"La API no devolvió objetos para {recurso}.")


def _obtener_por_id(recurso):
    objeto = obtener_recurso_por_id(recurso, _solicitar_id(recurso))
    if objeto is not None:
        _mostrar_ficha(recurso, objeto)


def _crear(recurso):
    resultado = crear_recurso(recurso, _solicitar_datos(recurso))
    if resultado is not None:
        print(f"{_RECURSOS[recurso]['nombre'].capitalize()} creado con éxito:")
        if resultado:
            print(resultado)


def _actualizar(recurso):
    resource_id = _solicitar_id(recurso)
    resultado = actualizar_recurso(recurso, resource_id, _solicitar_datos(recurso))
    if resultado is not None:
        print(
            f"{_RECURSOS[recurso]['nombre'].capitalize()} {resource_id} "
            "actualizado con éxito:"
        )
        if resultado:
            print(resultado)


def _eliminar(recurso):
    resource_id = _solicitar_id(recurso)
    if eliminar_recurso(recurso, resource_id):
        print(f"{_RECURSOS[recurso]['nombre'].capitalize()} {resource_id} eliminado con éxito.")
