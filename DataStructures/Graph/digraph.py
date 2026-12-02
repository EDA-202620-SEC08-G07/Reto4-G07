from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import vertex as vtx
from DataStructures.Graph import edge as edg

def new_graph(order):

    graph = {
        "vertices": mp.new_map(order, 0.5),
        "num_edges": 0
    }

    return graph

def insert_vertex(my_graph, key_u, info_u):

    vertex = vtx.new_vertex(key_u, info_u)

    my_graph["vertices"] = mp.put(
        my_graph["vertices"], key_u, vertex
    )

    return my_graph

def add_edge(my_graph, key_u, key_v, weight=1.0):

    if not mp.contains(my_graph["vertices"], key_u):
        raise Exception("El vertice de origen no existe")

    if not mp.contains(my_graph["vertices"], key_v):
        raise Exception("El vertice destino no existe")

    vertex_u = mp.get(my_graph["vertices"], key_u)

    edge = vtx.get_edge(vertex_u, key_v)

    if edge is None:

        vtx.add_adjacent(vertex_u, key_v, weight)

        my_graph["num_edges"] += 1

    else:

        edg.set_weight(edge, weight)

    return my_graph

def contains_vertex(my_graph, key):

    return mp.contains(my_graph["vertices"], key)

def order(my_graph):

    return mp.size(my_graph["vertices"])

def size(my_graph):
    return my_graph["num_edges"]

def degree(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)

    return vtx.degree(vertex)

def adjacents(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)

    adjacent_vertices = vtx.get_adjacents(vertex)

    return mp.key_set(adjacent_vertices)

def vertices(my_graph):
    return mp.key_set(my_graph["vertices"])

def get_vertex(my_graph, key):
    return mp.get(my_graph["vertices"], key)

def get_vertex_information(my_graph, key):
    vertex = get_vertex(my_graph, key)
    return vtx.get_value(vertex)
  
def update_vertex_info(my_graph, key, new_value):
    vertex = get_vertex(my_graph, key)
    vtx.set_value(vertex, new_value) 
    
def edges_vertex(my_graph, key_u):
    vertex = get_vertex(my_graph, key_u)
    adjacent_edges = vtx.get_adjacents(vertex)
    
    return mp.value_set(adjacent_edges)

def get_edge(my_graph, key_u, key_v):
    vertex = get_vertex(my_graph, key_u)
    return vtx.get_edge(vertex, key_v)