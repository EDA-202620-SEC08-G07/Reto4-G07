from DataStructures.Tree import rbt_node
from DataStructures.List import single_linked_list as sl
from DataStructures.List import array_list as al


def new_map():
    return {
        "root": None,
        "type": "RBT"
    }


def is_red(my_node):
    if my_node is None:
        return False
    return rbt_node.is_red(my_node)


def default_compare(key1, key2):
    if key1 < key2:
        return -1
    elif key1 > key2:
        return 1
    return 0


def rotate_left(h):
    x = h["right"]
    h["right"] = x["left"]
    x["left"] = h
    x["color"] = h["color"]
    rbt_node.change_color(h, rbt_node.RED)
    x["size"] = h["size"]
    h["size"] = 1 + size_tree(h["left"]) + size_tree(h["right"])
    return x


def rotate_right(h):
    x = h["left"]
    h["left"] = x["right"]
    x["right"] = h
    x["color"] = h["color"]
    rbt_node.change_color(h, rbt_node.RED)
    x["size"] = h["size"]
    h["size"] = 1 + size_tree(h["left"]) + size_tree(h["right"])
    return x


def flip_node_color(my_node):
    if my_node is not None:
        if is_red(my_node):
            rbt_node.change_color(my_node, rbt_node.BLACK)
        else:
            rbt_node.change_color(my_node, rbt_node.RED)
    return my_node


def flip_colors(h):
    flip_node_color(h)
    flip_node_color(h["left"])
    flip_node_color(h["right"])
    return h


def insert_node(root, key, value):
    if root is None:
        return rbt_node.new_node(key, value, rbt_node.RED)

    cmp = default_compare(key, root["key"])
    if cmp < 0:
        root["left"] = insert_node(root["left"], key, value)
    elif cmp > 0:
        root["right"] = insert_node(root["right"], key, value)
    else:
        root["value"] = value

    if is_red(root["right"]) and not is_red(root["left"]):
        root = rotate_left(root)

    if is_red(root["left"]) and is_red(root["left"]["left"]):
        root = rotate_right(root)

    if is_red(root["left"]) and is_red(root["right"]):
        root = flip_colors(root)

    root["size"] = 1 + size_tree(root["left"]) + size_tree(root["right"])
    return root


def put(my_rbt, key, value):
    my_rbt["root"] = insert_node(my_rbt["root"], key, value)
    rbt_node.change_color(my_rbt["root"], rbt_node.BLACK)
    return my_rbt


def get_node(root, key):
    if root is None:
        return None
    if root["key"] == key:
        return root
    elif key < root["key"]:
        return get_node(root["left"], key)
    else:
        return get_node(root["right"], key)


def get(my_rbt, key):
    if my_rbt is None or my_rbt["root"] is None:
        return None
    nodo = get_node(my_rbt["root"], key)
    if nodo is not None:
        return nodo["value"]
    return None


def contains(my_rbt, key):
    if my_rbt is None or my_rbt["root"] is None:
        return False
    return get_node(my_rbt["root"], key) is not None


def size_tree(root):
    if root is None:
        return 0
    return 1 + size_tree(root["left"]) + size_tree(root["right"])


def size(my_rbt):
    if my_rbt is None or my_rbt["root"] is None:
        return 0
    return size_tree(my_rbt["root"])


def is_empty(my_rbt):
    if my_rbt is None or my_rbt["root"] is None:
        return True
    return False


def key_set_tree(root, keys):
    if root is not None:
        key_set_tree(root["left"], keys)
        sl.add_last(keys, root["key"])
        key_set_tree(root["right"], keys)
    return keys


def key_set(my_rbt):
    keys = sl.new_list()
    if my_rbt is None or my_rbt["root"] is None:
        return keys
    key_set_tree(my_rbt["root"], keys)
    return keys


def value_set_tree(root, values):
    if root is not None:
        value_set_tree(root["left"], values)
        sl.add_last(values, root["value"])
        value_set_tree(root["right"], values)
    return values


def value_set(my_rbt):
    values = sl.new_list()
    if my_rbt is None or my_rbt["root"] is None:
        return values
    value_set_tree(my_rbt["root"], values)
    return values


def get_min_node(root):
    actual = root
    while actual["left"] is not None:
        actual = actual["left"]
    return actual


def get_min(my_rbt):
    if my_rbt is None or my_rbt["root"] is None:
        return None
    min_node = get_min_node(my_rbt["root"])
    return min_node["key"]


def get_max_node(root):
    actual = root
    while actual["right"] is not None:
        actual = actual["right"]
    return actual


def get_max(my_rbt):
    if my_rbt is None or my_rbt["root"] is None:
        return None
    max_node = get_max_node(my_rbt["root"])
    return max_node["key"]


def left_key(my_rbt):
    return get_min(my_rbt)


def right_key(my_rbt):
    return get_max(my_rbt)


def height_tree(root):
    if root is None:
        return 0
    return 1 + max(height_tree(root["left"]), height_tree(root["right"]))


def height(my_rbt):
    if my_rbt is None or my_rbt["root"] is None:
        return 0
    return height_tree(my_rbt["root"])


def keys_range(root, key_lo, key_hi, keys):
    if root is None:
        return keys
    if key_lo < root["key"]:
        keys_range(root["left"], key_lo, key_hi, keys)
    if key_lo <= root["key"] <= key_hi:
        al.add_last(keys, root["key"])
        new_node = {"info": root["key"], "next": None}
        if keys.get("first") is None:
            keys["first"] = new_node
            keys["last"] = new_node
        else:
            keys["last"]["next"] = new_node
            keys["last"] = new_node
    if key_hi > root["key"]:
        keys_range(root["right"], key_lo, key_hi, keys)
    return keys


def keys(my_rbt, key_lo, key_hi):
    result = al.new_list()
    result["first"] = None
    result["last"] = None
    if my_rbt is not None and my_rbt["root"] is not None:
        keys_range(my_rbt["root"], key_lo, key_hi, result)
    return result


def values_range(root, key_lo, key_hi, values):
    if root is None:
        return values
    if key_lo < root["key"]:
        values_range(root["left"], key_lo, key_hi, values)
    if key_lo <= root["key"] <= key_hi:
        al.add_last(values, root["value"])
        new_node = {"info": root["value"], "next": None}
        if values.get("first") is None:
            values["first"] = new_node
            values["last"] = new_node
        else:
            values["last"]["next"] = new_node
            values["last"] = new_node
    if key_hi > root["key"]:
        values_range(root["right"], key_lo, key_hi, values)
    return values


def values(my_rbt, key_lo, key_hi):
    result = al.new_list()
    result["first"] = None
    result["last"] = None
    if my_rbt is not None and my_rbt["root"] is not None:
        values_range(my_rbt["root"], key_lo, key_hi, result)
    return result
