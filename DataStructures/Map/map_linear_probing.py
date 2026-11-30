from DataStructures.Map import map_functions as mp
import random as rd
from DataStructures.List import array_list as lt
from DataStructures.Map import map_entry as me


def new_map(num_elements, load_factor, prime=109345121):
    capacity = mp.next_prime(num_elements//load_factor)
    scale = rd.randint(1, prime-1)
    shift = rd.randint(0, prime-1)
    hash_table = {"prime": prime,
                  "capacity": capacity , 
                  "scale": scale , 
                  "shift": shift ,
                  "table": lt.new_list() ,
                  "current_factor": 0 ,
                  "limit_factor": load_factor ,
                  "size": 0 ,
                  }
    for i in range(capacity):
        entry = me.new_map_entry(None, None)
        lt.add_last(hash_table["table"], entry)
    return hash_table


def find_slot(my_map, key, hash_value):
    position = hash_value 
    
    while True:
        
        entry = my_map["table"]["elements"][position
                                            ]
        if entry["key"] == None:
            occupied = False
            return occupied, position
    

        if entry["key"] == key:
            occupied = True
            return occupied, position
    
        position = (position + 1) % my_map["capacity"] 
    

 

def rehash(my_map):
    tabla_anterior = my_map["table"]
    
    capacidad_anterior = my_map["capacity"]
    capacidad_nueva = mp.next_prime(capacidad_anterior * 2)
    
    my_map["capacity"] = capacidad_nueva
    my_map["table"] = lt.new_list()
    
    for i in range(capacidad_nueva):
        entry = me.new_map_entry(None, None)
        lt.add_last(my_map["table"], entry)
    
    
    my_map["size"] = 0
    my_map["current_factor"] = 0
    
    for i in range(capacidad_anterior):
        entry = tabla_anterior["elements"][i]
        
        if entry["key"] is not None:
            put(my_map, entry["key"], entry["value"])
    
    return my_map


def put(my_map, key, value):
    hash = mp.hash_value(my_map, key)
    occupied, position = find_slot(my_map, key, hash)
    
    if occupied:
        entry = my_map["table"]["elements"][position]
        me.set_value (entry, value)
        
    else:
        entry = me.new_map_entry(key, value)
        my_map["table"]["elements"][position] = entry
        my_map["size"] += 1
        
        my_map["current_factor"] = (my_map["size"] / my_map["capacity"])
    
        if my_map["current_factor"] > my_map["limit_factor"]:
            my_map = rehash(my_map)
        
    return my_map

def contains(my_map, key):
    
    hash = mp.hash_value(my_map, key) #calculo en que posición debería empezar a buscar la llave
    occupied, position = find_slot(my_map, key, hash) #busca esta llave usando la posición inicial y find_slot nos ayuda por si hay colisiones
    
    if occupied == True:
        return True
    else:
        return False
    

def get(my_map, key):
    
    hash = mp.hash_value(my_map, key)
    occupied, position = find_slot(my_map, key, hash)
    
    if occupied:
        entry = my_map["table"]["elements"][position]
        return me.get_value(entry)
    else:
        return None
    
def remove(my_map, key):
    
    hash = mp.hash_value(my_map, key)
    occupied, position = find_slot(my_map, key, hash)
    
    entry = my_map["table"]["elements"][position]
    if occupied:
        entry["key"] = "__EMPTY__"
        entry["value"] = "__EMPTY__"
        my_map["size"] -= 1
        my_map["current_factor"] = my_map["size"] / my_map["capacity"]
        return my_map
    
def size(my_map):
    return my_map["size"]

def is_empty(my_map):
    if my_map["size"] == 0:
        return True
    else:
        return False
    
def key_set(my_map):
    lista_llaves = lt.new_list()
    
    for i in range(my_map["capacity"]):
        entry = my_map["table"]["elements"][i]
        
        if entry["key"] is not None and entry["key"] != "__EMPTY__":
            lt.add_last(lista_llaves, entry["key"])
    
    return lista_llaves

def value_set(my_map):
    lista_values = lt.new_list()
    
    for i in range(my_map["capacity"]):
        entry = my_map["table"]["elements"][i]
        
        if entry["key"] is not None and entry["key"] != "__EMPTY__":
            lt.add_last(lista_values, entry["value"])
    
    return lista_values
       
    
    
    
    
    
    
    
    


    