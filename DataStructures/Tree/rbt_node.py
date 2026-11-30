"""
Estructura que contiene la información a guardar en un nodo de un árbol rojinegro (RBT)
"""

RED = True
BLACK = False


def new_node(key, value, color=RED):
    """
    Crea una nueva entrada (nodo) de un árbol rojinegro con una llave y un valor dados.
    """
    node = {
        "key": key,
        "value": value,
        "color": color,
        "size": 1,
        "left": None,
        "right": None,
        "type": "RBT",
    }
    return node


def is_red(my_node):
    """
    Indica si un nodo es de color rojo.
    """
    if my_node is None:
        return False
    return my_node.get("color") == RED


def change_color(my_node, color):
    """
    Cambia el color de un nodo.
    """
    if my_node is not None:
        my_node["color"] = color
    return my_node


def get_value(my_node):
    """
    Obtiene el valor de un nodo.
    """
    if my_node is not None:
        return my_node.get("value")
    return None


def get_key(my_node):
    """
    Obtiene la llave de un nodo.
    """
    if my_node is not None:
        return my_node.get("key")
    return None
