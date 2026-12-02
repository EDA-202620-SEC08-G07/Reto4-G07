from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import digraph as gr
from DataStructures.Stack import stack as st

def dfs(my_graph, source):
    
    visited_map = mp.new_map(gr.order(my_graph), 0.5)
    
    info = {
        "marked": True,
        "edge_from": None
    }
    
    visited_map = mp.put(visited_map, source, info)
    visited_map = dfs_vertex(my_graph, source, visited_map)
    
    return visited_map
    

def dfs_vertex(my_graph, vertex, visited_map):
    adjacent_vertices = gr.adjacents(my_graph, vertex)
    
    for i in range(adjacent_vertices["size"]):
        adjacent = adjacent_vertices["elements"][i]
        
        if not mp.contains(visited_map, adjacent):
            info = {
                "marked": True,
                "edge_from": vertex
            }
            
            visited_map = mp.put(visited_map, adjacent, info)
            visited_map = dfs_vertex(my_graph, adjacent, visited_map)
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

    
