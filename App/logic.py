import time
import csv
import os

from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import digraph as gr
from DataStructures.Graph import bfs
from DataStructures.Graph import dijsktra as dj
from DataStructures.Graph import digraph as gr
from DataStructures.List import array_list as lt
from DataStructures.Stack import stack as st

def new_logic():
    """
    Crea el catalogo para almacenar las estructuras de datos
    """
    catalog = {
        "graph_time": None,
        "graph_distance": None,
        "edges_info": None,
        "nodes": None,
        "total_nodes": 0,
        "total_edges": 0,
        "graph_undirected": None,
        "total_edges_undirected": 0,
        "load_time": 0,
        "load_stats": {}
    }
    return catalog

def get_time():
    return float(time.perf_counter() * 1000)

def delta_time(start, end):
    return float(end - start)


# Funciones para la carga de datos


def load_data(catalog, size="05"):
    """
    Carga los datos del reto
    """
    start_time = get_time()

    nodes_file = os.path.join("Data", f"nodes-{size}.csv")
    edges_file = os.path.join("Data", f"edges-{size}.csv")

    # Leer los nodos
    with open(nodes_file, encoding="utf-8") as file:
        nodes_data = list(csv.DictReader(file))

    # Crear las estructuras según la cantidad de nodos
    total_nodes = len(nodes_data)

    catalog["graph_time"] = gr.new_graph(total_nodes)
    catalog["graph_distance"] = gr.new_graph(total_nodes)
    catalog["graph_undirected"] = gr.new_graph(total_nodes)
    catalog["nodes"] = mp.new_map(total_nodes, 0.5)
    catalog["edges_info"] = {}

    # Insertar los nodos en ambos grafos
    for node in nodes_data:

        node_id = int(node["node_id"])

        node_info = {
            "node_id": node_id,
            "latitude": float(node["latitude"]),
            "longitude": float(node["longitude"]),
            "traffic_signal": node["traffic_signal"] == "True"
        }

        gr.insert_vertex(catalog["graph_time"], node_id, node_info)
        gr.insert_vertex(catalog["graph_distance"], node_id, node_info)
        gr.insert_vertex(catalog["graph_undirected"], node_id, node_info)
        mp.put(catalog["nodes"], node_id, node_info)

    # Leer los segmentos
    with open(edges_file, encoding="utf-8") as file:
        edges_data = list(csv.DictReader(file))

    # Insertar las aristas en los grafos
    for edge in edges_data:

        source = int(edge["source"])
        target = int(edge["target"])

        distance = float(edge["distance_m"])
        travel_time = float(edge["travel_time_s"])

        gr.add_edge(
            catalog["graph_time"],
            source,
            target,
            travel_time
        )

        gr.add_edge(
            catalog["graph_distance"],
            source,
            target,
            distance
        )
        
        #grafo no dirigido
        
        gr.add_edge(
            catalog["graph_undirected"],
            source,
            target,
            distance
        )

        if edge["oneway"] == "True":
            gr.add_edge(
                catalog["graph_undirected"],
                target,
                source,
                distance
            )

        edge_info = {
            "edge_id": int(edge["edge_id"]),
            "source": source,
            "target": target,
            "distance_m": distance,
            "speed_kph": float(edge["speed_kph"]),
            "travel_time_s": travel_time,
            "highway": edge["highway"],
            "oneway": edge["oneway"] == "True",
            "name": edge["name"]
        }

        catalog["edges_info"][(source, target)] = edge_info

    # Totales de los grafos
    catalog["total_nodes"] = total_nodes
    catalog["total_edges"] = gr.size(catalog["graph_time"])
    catalog["total_edges_undirected"] = gr.size(catalog["graph_undirected"])

    # Obtener y ordenar los nodos por ID
    nodes_list = [
        mp.get(catalog["nodes"], int(node["node_id"]))
        for node in nodes_data
    ]

    nodes_list = sorted(nodes_list, key=lambda node: node["node_id"])

    # Obtener y ordenar los arcos por ID
    edges_list = list(catalog["edges_info"].values())
    edges_list = sorted(edges_list, key=lambda edge: edge["edge_id"])

    # Encontrar el arco con mayor tiempo
    max_time_edge = max(
        edges_list,
        key=lambda edge: (edge["travel_time_s"], -edge["edge_id"])
    )

    # Encontrar el arco con mayor distancia
    max_distance_edge = max(
        edges_list,
        key=lambda edge: (edge["distance_m"], edge["edge_id"])
    )

    # Estadísticas de carga
    catalog["load_stats"] = {
        "traffic_signals": sum(
            1 for node in nodes_list if node["traffic_signal"]
        ),
        "oneway_edges": sum(
            1 for edge in edges_list if edge["oneway"]
        ),
        "max_time_edge": max_time_edge,
        "max_distance_edge": max_distance_edge,
        "first_nodes": nodes_list[:5],
        "last_nodes": nodes_list[-5:],
        "first_edges": edges_list[:5],
        "last_edges": edges_list[-5:]
    }

    # Tiempo total de carga
    end_time = get_time()
    catalog["load_time"] = delta_time(start_time, end_time)

    return catalog


    

# Funciones de consulta sobre el catálogo


def req_1(catalog, origin, destination):
    """
    Retorna el resultado del requerimiento 1
    """
    start_time = get_time()
    origin = int(origin)
    destination = int(destination)
    
    graph = catalog["graph_time"]
    
    #verifico que los nodos existen
    if not gr.contains_vertex(graph, origin):
        return None
    if not gr.contains_vertex(graph, destination):
        return None
    
    #ejecuto BFS desde el origen
    search = bfs.bfs(graph, origin)
    
    #verifico si existe una ruta
    if not bfs.has_path_to(destination, search):
        return None
    
    #reconstruyo la ruta
    path_stack = bfs.path_to(destination, search)
    
    route = []
    
    while not bfs.st.is_empty(path_stack):
        route.append(bfs.st.pop(path_stack))
    
    #recupero info de nodos y segmentos
    route_nodes = []
    route_edges = []
    
    total_distance = 0
    total_time = 0
    
    for i in range(len(route)):
        node_id = route[i]
        node_info = mp.get(catalog["nodes"], node_id)
        
        route_nodes.append(node_info)
        
        if i < len(route) - 1:
            next_node = route[i + 1]
            
            edge_info = catalog["edges_info"][(node_id, next_node)]
            
            route_edges.append(edge_info)
            
            total_distance += edge_info["distance_m"]
            total_time += edge_info["travel_time_s"]
    end_time = get_time()
    execution_time = delta_time(start_time, end_time)
            
    return {
        "origin": origin,
        "destination": destination,
        "route": route,
        "route_nodes": route_nodes,
        "route_edges": route_edges,
        "segments": len(route_edges),
        "total_distance": total_distance,
        "total_time": total_time,
        "execution_time": execution_time,
        "total_nodes": len(route)
    }


def req_2(catalog):
    """
    Retorna el resultado del requerimiento 2
    """
    # TODO: Modificar el requerimiento 2
    pass


def req_3(catalog):
    """
    Retorna el resultado del requerimiento 3
    """
    # TODO: Modificar el requerimiento 3
    pass


def req_4(catalog, origin):
    """
    Compara los tiempos mínimos y las distancias mínimas
    desde un nodo inicial hacia todos los nodos alcanzables.
    """
    start_time = get_time()
    
    origin = int(origin)
    
    graph_time = catalog["graph_time"]
    graph_distance = catalog["graph_distance"]
    
    #verifico que el nodo incial si exista
    if not gr.contains_vertex(graph_time, origin):
        return None
    
    #ejectuo dikkstra para tiempo y distancia
    search_time = dj.dijkstra(graph_time, origin)
    search_distance = dj.dijkstra(graph_distance, origin)
    
    #obtengo todos los nodos del grafo
    vertices = gr.vertices(graph_time)
    
    reachable = []
    
    for i in range(vertices["size"]):
        node = lt.get_element(vertices, i)
        
        #verifico si el nodo es alcanzable en ambos grafos
        if (dj.has_path_to(node, search_time)
            and dj.has_path_to(node, search_distance)):

            #obtengo caminos minimos
            path_time = dj.path_to(node, search_time)
            path_distance = dj.path_to(node, search_distance)
            
            #obtengo cantidad de nodos de cada camino
            total_nodes_time = st.size(path_time)
            total_nodes_distance = st.size(path_distance)
            
            #obtengo costos minimos
            minimum_time = dj.dist_to(node, search_time)
            minimum_distance = dj.dist_to(node, search_distance)
            
            info = {
                "node_id": node,
                "total_nodes_time": total_nodes_time,
                "minimum_time": minimum_time,
                "total_nodes_distance": total_nodes_distance,
                "minimum_distance": minimum_distance
            }
            
            reachable.append(info)
    #ordenar nodos alcanzables por id
    reachable.sort(key=lambda node: node["node_id"])
    
    if len(reachable) == 0:
        return None
    
    #calcular nodos alcanzables y no alcanzables
    total_reachable = len(reachable)
    total_unreachable = catalog["total_nodes"] - total_reachable
    
    #encuentro nodo mas lejano en tiempo
    farthest_time = max(
        reachable,
        key=lambda node: (node["minimum_time"], -node["node_id"])
    )
    #encuentro nodo mas lejano en distancia
    farthest_distance = max(
        reachable, 
        key=lambda node: (node["minimum_distance"], -node["node_id"])
    )
    
    end_time = get_time()
    
    execution_time = delta_time(start_time, end_time)
    
    return {
        "origin": origin,
        "execution_time": execution_time,
        "total_reachable": total_reachable,
        "total_unreachable": total_unreachable,
        "farthest_time": farthest_time,
        "farthest_distance": farthest_distance,
        "reachable_nodes": reachable
    }


def req_5(catalog):
    """
    Retorna el resultado del requerimiento 5
    """
    # TODO: Modificar el requerimiento 5
    pass

def req_6(catalog):
    """
    Retorna el resultado del requerimiento 6
    """
    # TODO: Modificar el requerimiento 6
    pass


# Funciones para medir tiempos de ejecucion

def get_time():
    """
    devuelve el instante tiempo de procesamiento en milisegundos
    """
    return float(time.perf_counter()*1000)


def delta_time(start, end):
    """
    devuelve la diferencia entre tiempos de procesamiento muestreados
    """
    elapsed = float(end - start)
    return elapsed
