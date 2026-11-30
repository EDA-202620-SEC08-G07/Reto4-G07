from DataStructures.List import array_list as al
from DataStructures.Priority_queue import pq_entry as pqe

def default_compare_lower_value(father_node, child_node):
    return pqe.get_priority(father_node) <= pqe.get_priority(child_node)

def default_compare_higher_value(father_node, child_node):
    return pqe.get_priority(father_node) >= pqe.get_priority(child_node)

def new_heap(is_min_pq=True):
    elements = al.new_list()
    al.add_last(elements, None)
    
    if is_min_pq:
        cmp_function = default_compare_lower_value
    else:
        cmp_function = default_compare_higher_value
        
    heap = {
        "elements": elements,
        "size": 0,
        "cmp_function": cmp_function
    }
    
    return heap


def swim(my_heap, pos):
    found = False
    while pos > 1 and not found:
        parent = al.get_element(my_heap["elements"], int(pos//2))
        element = al.get_element(my_heap["elements"], pos)
        if not priority(my_heap, parent, element):
            al.exchange(my_heap["elements"], pos, int(pos//2))
            pos = pos//2
        else:
            found = True
    return my_heap

def insert(my_heap, priority, value):
    entry = pqe.new_pq_entry(priority, value)
    al.add_last(my_heap["elements"], entry)
    
    my_heap["size"] += 1
    
    swim(my_heap, my_heap["size"])
    return my_heap

def priority(my_heap, parent, child):
    return my_heap["cmp_function"](parent, child)

def exchange(my_heap, pos_1, pos_2):
    al.exchange(my_heap["elements"], pos_1, pos_2)
    return my_heap

def is_empty(my_heap):
    if size(my_heap) == 0:
        return True
    else:
        return False

def size(my_heap):
    return my_heap["size"]

def get_first_priority(my_heap):
    if is_empty(my_heap):
        return None
    
    
    first = al.get_element(my_heap["elements"], 1)
    
    return pqe.get_value(first)

def remove(my_heap):
    if is_empty(my_heap):
        return None
    
    first = al.get_element(my_heap["elements"], 1)
    exchange(my_heap, 1, my_heap["size"])
    
    al.remove_last(my_heap["elements"])
    my_heap["size"] -= 1
    
    if not is_empty(my_heap):
        sink(my_heap, 1)
        
    return pqe.get_value(first)

def sink(my_heap, pos):
    size = my_heap["size"]
    found = False
    
    while 2 * pos <= size and not found:
        left = 2 * pos
        right = 2 * pos + 1
        
        child = left
        
        if right <= size:
            left_node = al.get_element(my_heap["elements"], left)
            right_node = al.get_element(my_heap["elements"], right)
            
            if not priority(my_heap, left_node, right_node):
                child = right
                
        parent = al.get_element(my_heap["elements"], pos)
        child_node = al.get_element(my_heap["elements"], child)
        
        if not priority(my_heap, parent, child_node):
            exchange(my_heap, pos, child)
            pos = child
        else:
            found = True
    return my_heap
    
def is_present_value(my_heap, value):
    pos = 1
    found = False
    
    while pos <= my_heap["size"] and not found:
        element = al.get_element(my_heap["elements"], pos)
        
        if pqe.get_value(element) == value:
            found = True
        else:
            pos += 1
        
    if found:
        return pos
    else:
        return -1
        
def contains(my_heap, value):
    return is_present_value(my_heap, value) != -1

def improve_priority(my_heap, priority, value):
    pos = is_present_value(my_heap, value)
    
    if pos != -1:
        entry = al.get_element(my_heap["elements"], pos)
        pqe.set_priority(entry, priority)
        swim(my_heap, pos)
    
    return my_heap