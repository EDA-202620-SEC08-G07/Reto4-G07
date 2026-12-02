from DataStructures.Priority_queue import priority_queue as pq
from math import inf
from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import digraph as gr
from DataStructures.Graph import dijsktra_structure as ds
from DataStructures.List import array_list as lt
from DataStructures.Stack import stack as st


def dijkstra(my_graph, source):
   
    structure = ds.new_dijsktra_structure(
        source, gr.order(my_graph)
    )

    visited = structure["visited"]
    priority = structure["pq"]

    vertices = gr.vertices(my_graph)

    # Inicializa todos los vertices
    for i in range(vertices["size"]):
        vertex = lt.get_element(vertices, i)

        info = {
            "marked": False,
            "edge_from": None,
            "dist_to": inf
        }

        mp.put(visited, vertex, info)

    
    info_source = {
        "marked": False,
        "edge_from": None,
        "dist_to": 0
    }

    mp.put(visited, source, info_source)
    pq.insert(priority, 0, source)
    while not pq.is_empty(priority):
        vertex = pq.remove(priority)

        info_vertex = mp.get(visited, vertex)

        if not info_vertex["marked"]:
            info_vertex["marked"] = True
            mp.put(visited, vertex, info_vertex)

            adjs = gr.adjacents(my_graph, vertex)

            for i in range(adjs["size"]):
                adj = lt.get_element(adjs, i)

                info_adj = mp.get(visited, adj)

                if not info_adj["marked"]:
                    edge = gr.get_edge(my_graph, vertex, adj)
                    weight = edge["weight"]

                    new_dist = info_vertex["dist_to"] + weight

                    if new_dist < info_adj["dist_to"]:
                        info_adj["dist_to"] = new_dist
                        info_adj["edge_from"] = vertex

                        mp.put(visited, adj, info_adj)
                        pq.insert(priority, new_dist, adj)

    return structure
def dist_to(key_v, aux_structure):
    visited = aux_structure["visited"]

    if mp.contains(visited, key_v):
        info = mp.get(visited, key_v)
        return info["dist_to"]

    return inf
def has_path_to(key_v, aux_structure):
    visited = aux_structure["visited"]

    if mp.contains(visited, key_v):
        info = mp.get(visited, key_v)
        return info["marked"]

    return False

def path_to(key_v, aux_structure):
    if not has_path_to(key_v, aux_structure):
        return None

    visited = aux_structure["visited"]

    path = st.new_stack()
    current = key_v

    while current is not None:
        st.push(path, current)

        info = mp.get(visited, current)
        current = info["edge_from"]

    return path