from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import digraph as gr
from DataStructures.Queue import queue as qu
from DataStructures.Stack import stack as st
from DataStructures.List import array_list as lt

def bfs(my_graph, source):
    #inicia recorrido y crea mapa de visitados
    visited_map = mp.new_map(gr.order(my_graph), 0.5)
    
    info = {
        "edge_from": None,
        "dist_to": 0,
        "marked": True
    }
    
    mp.put(visited_map, source, info)
    visited_map = bfs_vertex(my_graph, source, visited_map)
    
    return visited_map

def bfs_vertex(my_graph, source, visited_map):
    #recorre vertices por niveles y actualiza el mapa
    adjs = qu.new_queue()
    qu.enqueue(adjs, source)
    while not qu.is_empty(adjs):
        vertex = qu.dequeue(adjs)
        v_map = mp.get(visited_map, vertex)
        adjs_lst = gr.adjacents(my_graph, vertex)
        for i in range(adjs_lst["size"]):
            adj = lt.get_element(adjs_lst, i)
            if mp.get(visited_map, adj) is None:
                dist_to_adj = v_map["dist_to"] + 1
                mp.put(visited_map, adj, 
                        {"marked": True,"edge_from": vertex, "dist_to": dist_to_adj})
                qu.enqueue(adjs, adj)
    return visited_map
                         
        
        
        
    

def has_path_to(key_v, visited_map):
    if mp.contains(visited_map, key_v):
        info = mp.get(visited_map, key_v)
        return info["marked"]
    return False
    

def path_to(key_v, visited_map):
    if not has_path_to(key_v, visited_map):
        return None

    path = st.new_stack()
    current = key_v

    while current is not None:
        st.push(path, current)

        info = mp.get(visited_map, current)
        current = info["edge_from"]

    return path
            