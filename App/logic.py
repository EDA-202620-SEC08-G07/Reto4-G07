import time
import csv
import os

from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import digraph as gr
from DataStructures.Graph import bfs
from DataStructures.Graph import dijsktra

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
        "total_edges": 0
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

    nodes_file = os.path.join("Data", f"nodes-{size}.csv")
    edges_file = os.path.join("Data", f"edges-{size}.csv")

    # Leer los nodos
    with open(nodes_file, encoding="utf-8") as file:
        nodes_data = list(csv.DictReader(file))

    # Crear las estructuras según la cantidad de nodos
    total_nodes = len(nodes_data)

    catalog["graph_time"] = gr.new_graph(total_nodes)
    catalog["graph_distance"] = gr.new_graph(total_nodes)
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

    catalog["total_nodes"] = total_nodes
    catalog["total_edges"] = len(edges_data)

    return catalog


    

# Funciones de consulta sobre el catálogo


def req_1(catalog):
    """
    Retorna el resultado del requerimiento 1
    """
    # TODO: Modificar el requerimiento 1
    pass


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


def req_4(catalog):
    """
    Retorna el resultado del requerimiento 4
    """
    # TODO: Modificar el requerimiento 4
    pass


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
