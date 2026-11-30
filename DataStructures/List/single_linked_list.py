def new_list():
    newlist = {
        "first": None,

        "size": 0,
        "last": None
    } 
    return newlist

  
def get_element(my_list, pos):
    searchpos = 0
    node = my_list["first"]
    while searchpos < pos:
        node = node["next"]
        searchpos += 1
    return node["info"]

def is_present(my_list, element, cmp_function):
    is_in_array = False
    temp = my_list["first"]

    count = 0 
    while not is_in_array and temp is not None:
        if cmp_function(element, temp["info"]) == 0:
            is_in_array = True
        else:
            temp = temp["next"]
            count += 1 
    if not is_in_array:
        count = -1
    return count 

def add_first(my_list, element):
    
    new_node = {'info': element, 'next':None}
    if my_list['first'] is None:
        my_list['first'] = new_node
        my_list['last'] = new_node
    else:
        new_node['next'] = my_list['first']
        my_list['first'] = new_node
    my_list['size'] += 1
    return my_list

def add_last (my_list, element):
    new_node = {'info': element, 'next': None}
    if my_list["first"] is None:
        my_list["first"] = new_node
        my_list["last"]= new_node
    else:
        my_list["last"]["next"]= new_node   
        my_list["last"] = new_node
    my_list["size"] += 1
    return my_list

def size(my_list):
    return my_list["size"]

    
def first_element(my_list):
    size= my_list["size"]
    if size <0:
        return None
    else:
        primero= my_list["first"]
    return my_list["first"]["info"]
    


def is_empty(my_list):
    return my_list["size"] == 0
def size(my_list):
    return my_list["size"]
def last_element(my_list):
    if is_empty(my_list):
        raise Exception("indexError: list index out of range")
    return my_list["last"]["info"]
def delete_element(my_list, pos):
    if pos < 0 or pos >= my_list["size"]:
        raise Exception('IndexError: list index out of range')
    if pos == 0:
        my_list["first"] = my_list["first"]["next"]
        if my_list["size"] == 1:
            my_list["last"] = None
    else:
        prev = my_list["first"]
        for _ in range(pos - 1):
            prev = prev["next"]
        node_to_delete = prev["next"]
        prev["next"] = node_to_delete["next"]
        if node_to_delete == my_list["last"]:
            my_list["last"] = prev
    my_list["size"] -= 1
    return my_list

def remove_first(my_list):
    if is_empty(my_list):
        raise Exception("indexError: list index out of range")
    element = my_list["first"]["info"]
    my_list["first"] = my_list["first"]["next"]
    my_list["size"] -= 1
    if my_list["size"] == 0:
        my_list["last"] = None
    return element 

def remove_last(my_list):
    if is_empty(my_list):
            raise Exception("indexError: list index out of range")
    element = my_list["last"]["info"]
    if my_list["size"] == 1:
        my_list["first"] = None
        my_list["last"] = None
    else:
        node = my_list["first"]
        while node["next"] != my_list["last"]:
            node = node["next"]
        node["next"] = None
        my_list["last"] = node
    my_list["size"] -= 1
    return element
    
    
def insert_element(my_list, element, pos):
    if pos < 0 or pos > my_list["size"]:
        raise Exception("indexError: list index out of range")
    if pos == 0:
        return add_first(my_list, element)
    elif pos == my_list["size"]:
        return add_last(my_list, element)
    else:
        new_node = {"info": element, "next": None}
        prev = my_list["first"]
        for _ in range(pos - 1):
            prev = prev["next"]
        new_node["next"] = prev["next"]
        prev["next"] = new_node
        my_list["size"] += 1
        return my_list


def change_info(my_list, pos, new_info):
    
    if pos < 0 or pos >= my_list["size"]:
        raise Exception("indexError: list index out of range")
    node = my_list["first"]
    for i in range(pos):
        node = node["next"]
    node["info"] = new_info
    return my_list

def exchange(my_list, pos1, pos2):
    if pos1 < 0 or pos1 >= my_list["size"] or pos2 < 0 or pos2 >= my_list["size"]:
        raise Exception("indexError: list index out of range")
    node_1 = my_list["first"]
    for _ in range(pos1):
        node_1 = node_1["next"]

    node_2 = my_list["first"]
    for _ in range(pos2):
        node_2 = node_2["next"]

    node_1["info"], node_2["info"] = node_2["info"], node_1["info"]
    return my_list

def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= my_list["size"]:
        raise Exception('IndexError: list index out of range')

    new_l = new_list()
    node = my_list["first"]
    for _ in range(pos):
        node = node["next"]

    for _ in range(num_elements):
        if node is None:
            break
        new_l = add_last(new_l, node["info"])
        node = node["next"]

    return new_l

#inicio funciones de ordenamiento
def default_sort_criteria(element_1, element_2):
    is_sorted = False
    if element_1 < element_2:
        is_sorted = True
        
    return is_sorted

def selection_sort(my_list, sort_crit):
    
    actual = my_list["first"]

    while actual != None:
        menor = actual
        siguiente = actual["next"]

        while siguiente != None:
            if sort_crit(siguiente["info"], menor["info"]):
                menor = siguiente

            siguiente = siguiente["next"]

        n = actual["info"]
        actual["info"] = menor["info"]
        menor["info"] = n

        actual = actual["next"]
        
    return my_list

def insertion_sort(my_list, sort_crit):
    if my_list["first"] is None:
        return my_list

    ordenada = None
    actual = my_list["first"]

    while actual is not None:
        siguiente = actual["next"]

        if ordenada is None or sort_crit(actual["info"], ordenada["info"]):
            actual["next"] = ordenada
            ordenada = actual
        else:
            recorrido = ordenada

            while recorrido["next"] is not None and not sort_crit(actual["info"], recorrido["next"]["info"]):
                recorrido = recorrido["next"]

            actual["next"] = recorrido["next"]
            recorrido["next"] = actual

        actual = siguiente

    my_list["first"] = ordenada
    return my_list
    
    
    
    


def shell_sort(my_list, sort_crit):
    size = my_list["size"]
    gap = size // 2
    
    while gap > 0:
        
        for i in range(gap, size):
            j = i
            
            while j >= gap and sort_crit(get_element(my_list, j), get_element(my_list, j- gap)):
                exchange(my_list, j, j - gap)
                j -= gap
            
        gap //= 2
        
    return my_list
    
    
def merge_sort(my_list, sort_crit):
    
    if my_list["size"] <= 1:
        return my_list
    
    medio = my_list["size"] // 2
    left = sub_list(my_list, 0, medio)
    right = sub_list(my_list, medio, my_list["size"] - medio)
    
    merge_sort(left , sort_crit)
    merge_sort(right , sort_crit)
    
    merged = new_list()
    left_node = left["first"]
    right_node = right["first"]
    
    while left_node is not None and right_node is not None:
        if sort_crit(right_node["info"], left_node["info"]):
            add_last(merged, right_node["info"])
            right_node = right_node["next"]
        else: 
            add_last(merged, left_node["info"])
            left_node = left_node["next"]
    while left_node is not None:
        add_last(merged, left_node["info"])
        left_node = left_node["next"]
    while right_node is not None:
        add_last(merged, right_node["info"])
        right_node = right_node["next"]
        
    my_list["first"] = merged["first"]
    my_list["last"] = merged["last"]
    return my_list

def quick_sort(my_list, sort_crit): 
    if my_list["size"] <= 1:
        return my_list

    medio = my_list["size"] // 2
    pivote = get_element(my_list, medio)
    menores = new_list()
    mayores_iguales = new_list()
    
    nodo = my_list["first"]
    i = 0
    while nodo is not None:
        if i != medio:
            if sort_crit(nodo["info"], pivote):
                add_last(menores, nodo["info"])
            else: 
                add_last(mayores_iguales, nodo["info"])
        nodo = nodo["next"]
        i += 1
        
    quick_sort(menores, sort_crit)
    quick_sort(mayores_iguales, sort_crit)
    
    add_last(menores, pivote)
    nodo = mayores_iguales["first"]
    while nodo is not None:
        add_last(menores, nodo["info"])
        nodo = nodo["next"]
    my_list["first"] = menores["first"]
    my_list["last"] = menores["last"]
    return my_list

