from DataStructures.Tree import bst_node as bs
from DataStructures.List import single_linked_list as sl

def new_map():
    return {
        "root": None, 
        "size": 0
    }
    
def default_compare(key1, key2):
    if key1 == key2:
        return 0
    elif key1 < key2:
        return -1
    return 1

def put(my_bst, key, value):
    if not contains(my_bst, key):
        my_bst["size"] += 1

    my_bst["root"] = insert_node(my_bst["root"], key, value)

    return my_bst


def insert_node(root, key, value):
    if root is None:
        return bs.new_node(key, value)

    comparison = default_compare(key, root["key"])

    if comparison < 0:
        root["left"] = insert_node(root["left"], key, value)

    elif comparison > 0:
        root["right"] = insert_node(root["right"], key, value)

    else:
        root["value"] = value

    return root


    
def get_node(root, key):
    if root is None:
        return None

    comparacion = default_compare(key, root["key"])

    if comparacion == 0:
        return root
    elif comparacion < 0:
        return get_node(root["left"], key)
    else:
        return get_node(root["right"], key)
    


def get(my_bst, key):
    """
    Retorna el valor asociado a la llave 'key' en el arbol binario de busqueda 'my_bst'.
    """
    node = get_node(my_bst["root"], key)

    if node is not None:
        return node["value"]
    else:
        return None
    
    
def size_tree(root):
    if root is None:
        return 0
    
    return 1 + size_tree(root["left"]) + size_tree(root["right"])
        
    

def size(my_bst):
    return size_tree(my_bst["root"])


def contains(my_bst,key):
   
 l = get(my_bst,key)   
 if l == None:
        return False
 else:
        return True
 

def is_empty(my_bst):
 if my_bst["root"] is None:
        return True
 else:
     return False

def key_set(my_bst):
    llaves = sl.new_list()
    key_set_tree(my_bst["root"], llaves)
    return llaves


def key_set_tree(my_node, llaves):
    if my_node is not None:
        key_set_tree(my_node["left"], llaves)
        sl.add_last(llaves, my_node["key"])
        key_set_tree(my_node["right"], llaves)

    return llaves
    
def value_set(my_bst):
    values = sl.new_list()
    value_set_tree(my_bst["root"], values)
    return values
    
def value_set_tree(my_node,values):
    if my_node is not None:
        value_set_tree(my_node["left"], values )
        sl.add_last(values,my_node["value"])  
        value_set_tree(my_node["right"], values) 
    return values   
        

def get_min_root(root):

    while root["left"] is not None:
        root = root["left"]
    return root["key"]

def get_min (my_bst):
    return get_min_root(my_bst["root"])

def get_max_root (root):
    while root["right"] is not None:
        root = root["right"]
    return root["key"]
    
 
def get_max(my_bst):
    return get_max_root(my_bst["root"])

def delete_min_tree(root):
    if root is None:
        return None

    if root["left"] is None:
        return root["right"]

    root["left"] = delete_min_tree(root["left"])
    root["size"] -= 1

    return root


def delete_min(my_bst):
    if my_bst["root"] is not None:
        my_bst["root"] = delete_min_tree(my_bst["root"])
        my_bst["size"] -= 1

    return my_bst

def delete_max_tree(root):
    if root is None:
        return None

    if root["right"] is None:
        return root["left"]

    root["right"] = delete_max_tree(root["right"])
    root["size"] -= 1

    return root


def delete_max(my_bst):
    if my_bst["root"] is not None:
        my_bst["root"] = delete_max_tree(my_bst["root"])
        my_bst["size"] -= 1

    return my_bst

#funciones para solucionar errores sugeridas por chatgpt

def height_tree(root):
    if root is None:
        return -1

    left_height = height_tree(root["left"])
    right_height = height_tree(root["right"])

    return 1 + max(left_height, right_height)


def height(my_bst):
    return height_tree(my_bst["root"])
        
        
            
    

    


    
    