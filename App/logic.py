import math
import time
import csv
import os
import heapq

from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import digraph as gr
from DataStructures.Graph import bfs
from DataStructures.Graph import dijsktra as dj
from DataStructures.Graph import digraph as gr
from DataStructures.List import array_list as lt
from DataStructures.Stack import stack as st
from DataStructures.Graph import prim_structure as prim
from DataStructures.Graph import edge as edg
from DataStructures.Priority_queue import priority_queue as pq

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


def _build_route_summary(catalog, route):
    """
    Construye el resumen de nodos, arcos, distancia, tiempo base y tiempo
    adicional por semáforos (30 s por nodo intermedio con semáforo) de una ruta.
    """
    route_nodes = []
    route_edges = []
    total_distance = 0.0
    base_time = 0.0
    signal_time = 0.0

    for i, node_id in enumerate(route):
        node_info = mp.get(catalog["nodes"], node_id)
        route_nodes.append(node_info)

        # Los semáforos en origen y destino no suman tiempo adicional
        if 0 < i < len(route) - 1:
            if node_info is not None and node_info["traffic_signal"]:
                signal_time += 30.0

        if i < len(route) - 1:
            next_node = route[i + 1]
            edge_info = catalog["edges_info"][(node_id, next_node)]
            route_edges.append(edge_info)
            total_distance += edge_info["distance_m"]
            base_time += edge_info["travel_time_s"]

    return {
        "route": route,
        "route_nodes": route_nodes,
        "route_edges": route_edges,
        "total_nodes": len(route),
        "segments": len(route_edges),
        "total_distance": total_distance,
        "base_time": base_time,
        "signal_time": signal_time,
        "total_time_with_signals": base_time + signal_time,
    }


def req_2(catalog, origin, destination, max_time):
    """
    Encuentra la ruta de tiempo mínimo entre dos intersecciones y determina
    si el destino puede alcanzarse dentro del tiempo máximo permitido.
    """
    start_time = get_time()

    try:
        origin = int(origin)
        destination = int(destination)
        max_time = float(max_time)
    except (TypeError, ValueError):
        return None

    graph = catalog.get("graph_time")
    if graph is None:
        return None

    if not gr.contains_vertex(graph, origin):
        return None
    if not gr.contains_vertex(graph, destination):
        return None

    search = dj.dijkstra(graph, origin)

    if not dj.has_path_to(destination, search):
        return None

    path_stack = dj.path_to(destination, search)
    route = []
    while not st.is_empty(path_stack):
        route.append(st.pop(path_stack))

    summary = _build_route_summary(catalog, route)
    total_time = summary["base_time"]
    within_limit = total_time <= max_time

    end_time = get_time()
    execution_time = delta_time(start_time, end_time)

    return {
        "origin": origin,
        "destination": destination,
        "max_time": max_time,
        "within_limit": within_limit,
        "route": summary["route"],
        "route_nodes": summary["route_nodes"],
        "route_edges": summary["route_edges"],
        "total_nodes": summary["total_nodes"],
        "segments": summary["segments"],
        "total_distance": summary["total_distance"],
        "total_time": total_time,
        "execution_time": execution_time,
    }


def req_3(catalog, origin, destination):
    """
    Encuentra la ruta de menor distancia entre dos nodos.
    """
    start_time = get_time()

    origin = int(origin)
    destination = int(destination)

    graph = catalog["graph_distance"]

    # Verificar que los nodos existan
    if not gr.contains_vertex(graph, origin):
        return None

    if not gr.contains_vertex(graph, destination):
        return None

    # Ejecutar Dijkstra usando las distancias
    search = dj.dijkstra(graph, origin)

    # Verificar si existe una ruta
    if not dj.has_path_to(destination, search):
        return None

    
    path_stack = dj.path_to(destination, search)

    route = []

    while not st.is_empty(path_stack):
        route.append(st.pop(path_stack))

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

            edge_info = catalog["edges_info"][
                (node_id, next_node)
            ]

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
        "total_nodes": len(route),
        "segments": len(route_edges),
        "total_distance": total_distance,
        "total_time": total_time,
        "execution_time": execution_time
    }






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



def haversine(lat1, lon1, lat2, lon2):
    """
    Calcula la distancia en metros entre dos coordenadas geográficas.
    """
    radio_tierra = 6371000

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radio_tierra * c




def haversine(lat1, lon1, lat2, lon2):
    """
    Calcula la distancia Haversine entre dos coordenadas.
    Retorna la distancia en metros.
    """
    radio_tierra = 6371000

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radio_tierra * c




def dijkstra_req5(adjacency, origin, targets=None):
    """
    Calcula caminos mínimos por distancia desde un nodo.
    Se detiene cuando encuentra todos los nodos objetivo.
    """

    distances = {origin: 0}
    parents = {}
    priority_queue = [(0, origin)]

    pending = set(targets) if targets is not None else None

    if pending is not None:
        pending.discard(origin)

    while priority_queue:

        current_distance, current = heapq.heappop(priority_queue)

        if current_distance > distances.get(current, float("inf")):
            continue

        if pending is not None and current in pending:

            pending.remove(current)

            if not pending:
                break

        for neighbor, weight in adjacency.get(current, []):

            new_distance = current_distance + weight

            if new_distance < distances.get(neighbor, float("inf")):

                distances[neighbor] = new_distance
                parents[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances, parents




def req_5(catalog, origin, radius):
    """
    Construye una red vial para conectar las intersecciones
    ubicadas dentro de una zona circular.
    Utiliza el grafo no dirigido.
    """

    start_time = get_time()

    origin = int(origin)
    radius = float(radius)

    if radius < 0:
        return None

    #  Obtener estructuras del catálogo
    nodes = catalog.get("nodes")
    edges_info = catalog.get("edges_info")
    graph = catalog.get("graph_undirected")

    if nodes is None or edges_info is None or graph is None:
        return None

    origin_info = mp.get(nodes, origin)

    if origin_info is None:
        return None

    #  Obtener vértices del grafo
    vertices = gr.vertices(graph)
    adjacency = {}

    for i in range(lt.size(vertices)):
        node_id = lt.get_element(vertices, i)
        adjacency[node_id] = []

    # Construir conexiones físicas sin duplicados
    connections = {}

    for edge in edges_info.values():

        source = edge["source"]
        target = edge["target"]

        pair = (min(source, target), max(source, target))

        current = connections.get(pair)

        if current is None:
            connections[pair] = edge

        elif (
            edge["distance_m"] < current["distance_m"]
            or (
                edge["distance_m"] == current["distance_m"]
                and edge["edge_id"] < current["edge_id"]
            )
        ):
            connections[pair] = edge

    #  Construir adyacencia no dirigida
    for pair, edge in connections.items():

        source, target = pair
        distance = edge["distance_m"]

        adjacency.setdefault(source, [])
        adjacency.setdefault(target, [])

        adjacency[source].append((target, distance))
        adjacency[target].append((source, distance))

    #  Encontrar nodos alcanzables desde el origen
    reachable = set()
    stack = [origin]

    while stack:

        current = stack.pop()

        if current in reachable:
            continue

        reachable.add(current)

        for neighbor, distance in adjacency.get(current, []):

            if neighbor not in reachable:
                stack.append(neighbor)

    
    origin_lat = origin_info["latitude"]
    origin_lon = origin_info["longitude"]

    zone_nodes = []

    for node_id in reachable:

        node_info = mp.get(nodes, node_id)

        if node_info is None:
            continue

        direct_distance = haversine(
            origin_lat,
            origin_lon,
            node_info["latitude"],
            node_info["longitude"]
        )

        if direct_distance <= radius * 1000:
            zone_nodes.append(node_id)

    zone_nodes.sort()

    # Caso de cero o un nodo
    if len(zone_nodes) <= 1:

        network_nodes = set(zone_nodes)
        traffic_signals = 0

        for node_id in network_nodes:

            info = mp.get(nodes, node_id)

            if info is not None and info["traffic_signal"]:
                traffic_signals += 1

        end_time = get_time()

        return {
            "origin": origin,
            "radius_km": radius,
            "zone_nodes": len(zone_nodes),
            "total_nodes": len(network_nodes),
            "total_edges": 0,
            "total_distance": 0,
            "traffic_signals": traffic_signals,
            "execution_time": delta_time(start_time, end_time),
            "edges": [],
            "unconnected_nodes": []
        }

    #Construir árbol de expansión mínima entre terminales
    visited_terminals = {zone_nodes[0]}

    best_distance = {
        node_id: float("inf")
        for node_id in zone_nodes
    }

    best_parent_terminal = {}
    best_previous = {}
    selected_edges = {}

    current_terminal = zone_nodes[0]

    while len(visited_terminals) < len(zone_nodes):

        
        pending_targets = set(zone_nodes) - visited_terminals

        distances, parents = dijkstra_req5(
            adjacency,
            current_terminal,
            pending_targets
        )

        # Actualizar distancias mínimas
        for terminal in pending_targets:

            distance = distances.get(
                terminal,
                float("inf")
            )

            if distance < best_distance[terminal]:

                best_distance[terminal] = distance
                best_parent_terminal[terminal] = current_terminal
                best_previous[terminal] = parents

        # Seleccionar la terminal pendiente más cercana
        next_terminal = None
        minimum_cost = float("inf")

        for terminal in pending_targets:

            if best_distance[terminal] < minimum_cost:

                minimum_cost = best_distance[terminal]
                next_terminal = terminal

        if next_terminal is None or minimum_cost == float("inf"):
            break

        
        previous_terminal = best_parent_terminal[next_terminal]
        parent_map = best_previous[next_terminal]

        path = [next_terminal]
        current = next_terminal

        while current != previous_terminal:

            current = parent_map.get(current)

            if current is None:
                break

            path.append(current)

        path.reverse()

        # Agregar las conexiones del camino
        for i in range(len(path) - 1):

            u = path[i]
            v = path[i + 1]

            pair = (min(u, v), max(u, v))

            if pair in connections:
                selected_edges[pair] = connections[pair]

        visited_terminals.add(next_terminal)
        current_terminal = next_terminal

    # Identificar nodos incluidos
    network_nodes = set()

    for pair in selected_edges:
        network_nodes.add(pair[0])
        network_nodes.add(pair[1])

    # Si no hay conexiones, incluir el nodo inicial.
    if not network_nodes:
        network_nodes.add(zone_nodes[0])

   
    ordered_pairs = sorted(
        selected_edges.keys(),
        key=lambda pair: (pair[0], pair[1])
    )

    result_edges = []
    total_distance = 0

    for pair in ordered_pairs:

        edge = selected_edges[pair]

        result_edges.append({
            "edge_id": edge["edge_id"],
            "source": edge["source"],
            "target": edge["target"],
            "name": edge["name"] if edge["name"] else "Vía sin nombre",
            "distance_m": edge["distance_m"]
        })

        total_distance += edge["distance_m"]

    # Contar semáforos
    traffic_signals = 0

    for node_id in network_nodes:

        node_info = mp.get(nodes, node_id)

        if node_info is not None and node_info["traffic_signal"]:
            traffic_signals += 1

    #  Identificar nodos de la zona no conectados
    unconnected_nodes = sorted(
        set(zone_nodes) - visited_terminals
    )

    # Tiempo de ejecución
    end_time = get_time()

    execution_time = delta_time(
        start_time,
        end_time
    )

    
    return {
        "origin": origin,
        "radius_km": radius,
        "zone_nodes": len(zone_nodes),
        "total_nodes": len(network_nodes),
        "total_edges": len(result_edges),
        "total_distance": total_distance,
        "traffic_signals": traffic_signals,
        "execution_time": execution_time,
        "edges": result_edges,
        "unconnected_nodes": unconnected_nodes
    }

def dijkstra_req6(graph, nodes_map, origin, destination):
    """
    Encuentra la ruta de menor tiempo desde origin hasta destination
    en el grafo dirigido, agregando 30 segundos por cada nodo intermedio
    que tenga semáforo.
    """
    distances = {origin: 0.0}
    parents = {origin: None}
    visited = set()
    heap = [(0.0, origin)]

    while heap:
        current_time, current = heapq.heappop(heap)

        if current in visited:
            continue
        visited.add(current)

        if current == destination:
            break

        adjs = gr.edges_vertex(graph, current)
        for i in range(lt.size(adjs)):
            edge = lt.get_element(adjs, i)
            neighbor = edg.to(edge)
            if neighbor in visited:
                continue

            travel_time = edg.weight(edge)
            signal_penalty = 0.0
            if neighbor != origin and neighbor != destination:
                node_info = mp.get(nodes_map, neighbor)
                if node_info is not None and node_info["traffic_signal"]:
                    signal_penalty = 30.0

            new_time = current_time + travel_time + signal_penalty
            if new_time < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_time
                parents[neighbor] = current
                heapq.heappush(heap, (new_time, neighbor))

    if destination not in visited:
        return None

    route = []
    current = destination
    while current is not None:
        route.append(current)
        current = parents.get(current)
    route.reverse()
    return route


def req_6(catalog, origin, destination):
    """
    Encuentra una ruta circular (ida y vuelta) entre origin y destination.
    La ruta de ida es la más rápida en tiempo (considerando 30 s por semáforo
    en nodos intermedios) y la de regreso tiene el menor número de segmentos.
    """
    start_time = get_time()

    try:
        origin = int(origin)
        destination = int(destination)
    except (TypeError, ValueError):
        return None

    graph = catalog.get("graph_time")
    nodes_map = catalog.get("nodes")
    if graph is None or nodes_map is None:
        return None

    if not gr.contains_vertex(graph, origin):
        return None
    if not gr.contains_vertex(graph, destination):
        return None

    # Ruta de ida: más rápida considerando 30 s por semáforo intermedio
    outbound_route = dijkstra_req6(graph, nodes_map, origin, destination)
    if outbound_route is None:
        return None

    # Ruta de regreso: menor número de segmentos (BFS en grafo dirigido)
    search_return = bfs.bfs(graph, destination)
    if not bfs.has_path_to(origin, search_return):
        return None

    return_stack = bfs.path_to(origin, search_return)
    return_route = []
    while not st.is_empty(return_stack):
        return_route.append(st.pop(return_stack))

    outbound_summary = _build_route_summary(catalog, outbound_route)
    return_summary = _build_route_summary(catalog, return_route)

    end_time = get_time()
    execution_time = delta_time(start_time, end_time)

    return {
        "origin": origin,
        "destination": destination,
        "execution_time": execution_time,
        "outbound": {
            "route": outbound_summary["route"],
            "route_edges": outbound_summary["route_edges"],
            "segments": outbound_summary["segments"],
            "total_distance": outbound_summary["total_distance"],
            "total_time": outbound_summary["total_time_with_signals"],
            "signal_time": outbound_summary["signal_time"],
        },
        "return_route": {
            "route": return_summary["route"],
            "route_edges": return_summary["route_edges"],
            "segments": return_summary["segments"],
            "total_distance": return_summary["total_distance"],
            "total_time": return_summary["total_time_with_signals"],
            "signal_time": return_summary["signal_time"],
        },
    }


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
