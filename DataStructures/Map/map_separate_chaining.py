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
        entry = lt.new_list()
        lt.add_last(hash_table["table"], entry)
    return hash_table


def default_compare(key, entry):
    
    if (key == me.get_key(entry)):
      return 0
    elif (key > me.get_key(entry)):
      return 1
  
    return -1
    

def rehash(my_map):
    tabla_anterior = my_map["table"]
    
    capacidad_anterior = my_map["capacity"]
    capacidad_nueva = mp.next_prime(capacidad_anterior * 2)
    
    my_map["capacity"] = capacidad_nueva
    my_map["table"] = lt.new_list()
    
    for i in range(capacidad_nueva):
        entry = lt.new_list()
        lt.add_last(my_map["table"], entry)
    
    
    my_map["size"] = 0
    my_map["current_factor"] = 0
    
    for i in range(capacidad_anterior):
        bucket = tabla_anterior["elements"][i]
        for j in bucket["elements"]:
            if j["key"] is not None:
                put(my_map, j["key"], j["value"])
        
    return my_map


def put(my_map, key, value):
    hash = mp.hash_value(my_map, key)
    lista = my_map["table"]["elements"][hash]
    
    for entry in lista["elements"]:  
        if default_compare(key, entry)== 0:
            me.set_value(entry, value)
            return my_map   
            
    entry = me.new_map_entry(key, value)
    lt.add_last(lista, entry)
    
    my_map["size"] += 1
    my_map["current_factor"] = my_map["size"] / my_map["capacity"]
    
    if my_map["current_factor"] > my_map["limit_factor"]:
        my_map = rehash(my_map)
        
    return my_map

def contains(my_map, key):
    hash = mp.hash_value(my_map, key)  
    lista = my_map["table"]["elements"][hash]
    
    for entry in lista["elements"]:
        if default_compare(key, entry) == 0:
            return True
    
    return False
    

def get(my_map, key):
    
    hash = mp.hash_value(my_map, key)
    lista = my_map["table"]["elements"][hash]
    
    for entry in lista["elements"]:
        if default_compare(key, entry) == 0:
            return me.get_value(entry)
    
    return None
        
    
def remove(my_map, key):
    
    hash = mp.hash_value(my_map, key)
    lista = my_map["table"]["elements"][hash]
    
    for i in range(lista["size"]):
        entry = lista["elements"][i]
    
        if default_compare(key, entry) == 0:
            lt.delete_element(lista, i)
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
        lista = my_map["table"]["elements"][i]
        
        for entry in lista["elements"]:
            lt.add_last(lista_llaves, me.get_key(entry))
    
    return lista_llaves
        
        

def value_set(my_map):
    lista_values = lt.new_list()
    
    for i in range(my_map["capacity"]):
        lista = my_map["table"]["elements"][i]
        
        for entry in lista["elements"]:
            lt.add_last(lista_values, me.get_value(entry))
    
    return lista_values
       
    
    
    
    
    
    
    
    


    