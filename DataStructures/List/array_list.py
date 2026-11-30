def  new_list():
    newlist = {
        "elements": [],
        "size": 0
    }
    return newlist

def get_element(my_list, index):
    return my_list['elements'][index]

def is_present(my_list, element, cmp_function):
    size = my_list["size"]
    for keypos in range(0, size): 
        info = my_list["elements"][keypos]
        if cmp_function(element, info) == 0:
            return keypos
    return -1


def add_first(my_list, element):
    my_list["elements"] = [element] + my_list["elements"]
    my_list["size"] +=1
    return my_list
    
def add_last(my_list, element):
    my_list["elements"].append(element)
    my_list["size"] += 1
    return my_list

def size(my_list):
    return my_list["size"]

def first_element(my_list):
    tamaño = size(my_list)
    
    if tamaño < 0:
        return None 
    else: 
        return my_list["elements"][0]
    
        

def is_empty(my_list):
    if size(my_list) == 0:
        return True
    else:
        return False
    

def last_element(my_list):

    if my_list["size"] == 0:
        raise IndexError("list index out of range")
    else:
        return my_list["elements"][-1]
    
def delete_element(my_list, pos):
    if pos < 0:
        raise IndexError("list index out of range")
    
    else:
        my_list["elements"].pop(pos)
        my_list["size"] -= 1
        
        return my_list
    
def remove_first(my_list):
    if my_list["size"] == 0:
        raise IndexError("list index out of range")
    else:
        first = my_list["elements"][0]
        my_list["elements"].pop(0)
        my_list["size"] -= 1
        return first
    
def remove_last(my_list):
    if my_list["size"] == 0:
        raise IndexError("list index out of range")
    else:
        last = my_list["elements"][-1]
        my_list["elements"].pop(-1)
        my_list["size"] -= 1
        return last
    
def insert_element(my_list, element, pos):
    my_list["elements"].insert(pos, element)
    my_list["size"] += 1
    return my_list

def change_info(my_list, pos, new_info):
    if pos < 0 or pos >= my_list["size"]:
        raise IndexError("list index out of range")
    else:
        my_list["elements"][pos] = new_info
        return my_list
        
def exchange(my_list, pos_1, pos_2):
    if (pos_1 < 0 or pos_1 >= my_list["size"]) or (pos_2 < 0 or pos_2 >= my_list["size"]):
        raise IndexError("list index out of range")
    else:
        my_list["elements"][pos_1], my_list["elements"][pos_2] = my_list["elements"][pos_2], my_list["elements"][pos_1]
        return my_list
    
        
def sub_list(my_list, pos_i, num_elements):
    if pos_i < 0 or pos_i >= my_list["size"]:
        raise IndexError("list index out of range")
    else:
        result = new_list()
        result["elements"] = my_list["elements"][pos_i:pos_i + num_elements]
        result["size"] = num_elements
        return result
    
# inicio funciones de ordenamiento :)
def default_sort_criteria(element_1, element_2):
    
    is_sorted = False
    if element_1 < element_2:
        is_sorted = True
    
    return is_sorted
        

def shell_sort(my_list, sort_crit):
    size = my_list["size"]
    gap = size // 2
    
    while gap > 0:
        for i in range(gap, size):
            current = my_list["elements"][i]
            j = i 
            
            while j >= gap and sort_crit(current, my_list["elements"][j - gap]):
                my_list["elements"][j] = my_list["elements"][j - gap]
                j -= gap
            
            my_list["elements"][j] = current
        
        gap //= 2
        
    return my_list

def selection_sort(my_list, sort_crit):
   
    tamaño = my_list["size"]
    elementos = my_list["elements"]

    for i in range(tamaño - 1):
        menor = i

        for j in range(i + 1, tamaño):
            if sort_crit(elementos[j], elementos[menor]):
                menor = j

        n = elementos[i]
        elementos[i] = elementos[menor]
        elementos[menor] = n
          
    return my_list


def insertion_sort(my_list, sort_crit):
    elements = my_list['elements']

    for i in range(1, my_list['size']):
        actual = elements[i]
        j = i - 1

        
        while j >= 0 and sort_crit(actual, elements[j]):
            elements[j + 1] = elements[j]
            j -= 1

        elements[j + 1] = actual

    my_list['elements'] = elements
    return my_list
    

def merge_sort(my_list, sort_crit):
    
    if my_list["size"] <= 1:
        return my_list
    
    medio = my_list["size"] //2
    left = sub_list(my_list, 0 , medio)
    right = sub_list(my_list , medio , my_list["size"] - medio)
    
    merge_sort(left, sort_crit)
    merge_sort(right , sort_crit)
    
    merged = []
    i = j = 0
    while i < left["size"] and j < right["size"]:
        if sort_crit(right["elements"][j] , left["elements"][i]):
            merged.append(right["elements"][j])
            j += 1
        else:
            merged.append(left["elements"][i])
            i += 1
    merged.extend(left["elements"][i:])
    merged.extend(right["elements"][j:])
    my_list["elements"] = merged
    my_list["size"] = len(merged)
    return my_list

def quick_sort(my_list, sort_crit):
    
    if my_list["size"] <= 1:
        return my_list
    
    medio = my_list["size"] // 2
    pivote = my_list["elements"][medio]
    menores = new_list()
    mayores_iguales = new_list()
    
    for i in range(my_list["size"]):
        if i != medio:
            elemento = my_list["elements"][i]
            if sort_crit(elemento, pivote):
                add_last(menores, elemento)
            else:
                add_last(mayores_iguales, elemento)
    quick_sort(menores, sort_crit)
    quick_sort(mayores_iguales, sort_crit)
    
    my_list["elements"] = menores["elements"] + [pivote] + mayores_iguales["elements"]
    my_list["size"] = len(my_list["elements"])
    return my_list

            

    
    
    
    
    
        

