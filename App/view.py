import sys
from unittest import result
from App import logic


def new_logic():
    """
        Se crea una instancia del controlador
    """
    return logic.new_logic()

def print_menu():
    print("Bienvenido")
    print("0- Cargar información")
    print("1- Ejecutar Requerimiento 1")
    print("2- Ejecutar Requerimiento 2")
    print("3- Ejecutar Requerimiento 3")
    print("4- Ejecutar Requerimiento 4")
    print("5- Ejecutar Requerimiento 5")
    print("6- Ejecutar Requerimiento 6")
    print("7- Salir")

def load_data(control):
    """
    Carga los datos e imprime las estadísticas correspondientes.
    """
    size = input("Seleccione el tamaño de los datos (05, 25, 50, 75, 100): ")

    logic.load_data(control, size)

    stats = control["load_stats"]

    print("\n========== INFORMACIÓN DE CARGA ==========")

    print("Tiempo de carga:", round(control["load_time"], 3), "ms")
    print("Total de nodos:", control["total_nodes"])
    print("Total de arcos dirigidos:", control["total_edges"])
    print("Total de arcos no dirigidos:", control["total_edges_undirected"])

    print("\n========== ESTADÍSTICAS ==========")

    max_time = stats["max_time_edge"]
    max_distance = stats["max_distance_edge"]

    print("Arco con mayor tiempo estimado:")
    print("ID:", max_time["edge_id"])
    print("Tiempo:", max_time["travel_time_s"], "segundos")

    print("\nArco con mayor distancia:")
    print("ID:", max_distance["edge_id"])
    print("Distancia:", max_distance["distance_m"], "metros")

    print("\nNodos con semáforo:", stats["traffic_signals"])
    print("Arcos de sentido único:", stats["oneway_edges"])

    print("\n========== PRIMEROS Y ÚLTIMOS NODOS ==========")

    nodes_to_show = stats["first_nodes"] + stats["last_nodes"]

    for node in nodes_to_show:
        print(
            "ID:", node["node_id"],
            "| Latitud:", node["latitude"],
            "| Longitud:", node["longitude"],
            "| Semáforo:", node["traffic_signal"]
        )

    print("\n========== PRIMEROS Y ÚLTIMOS ARCOS ==========")

    edges_to_show = stats["first_edges"] + stats["last_edges"]

    for edge in edges_to_show:
        print(
            "ID:", edge["edge_id"],
            "| Origen:", edge["source"],
            "| Destino:", edge["target"],
            "| Distancia:", edge["distance_m"],
            "| Velocidad:", edge["speed_kph"],
            "| Tiempo:", edge["travel_time_s"],
            "| Highway:", edge["highway"]
        )

    print("\nDatos cargados correctamente.")

    return control


def print_data(control, id):
    """
        Función que imprime un dato dado su ID
    """
    #TODO: Realizar la función para imprimir un elemento
    pass

def print_req_1(control):
    """
        Función que imprime la solución del Requerimiento 1 en consola
    """
    print("\nREQUERIMIENTO 1: Ruta con menor número de segmentos")

    origin = int(input("Ingrese el ID del nodo de origen: "))
    destination = int(input("Ingrese el ID del nodo de destino: "))

    result = logic.req_1(control, origin, destination)

    if result is None:
        print("\nNo existe una ruta entre los nodos ingresados.")
        return

    print("\nRESULTADOS")
    print("Tiempo de ejecución:", round(result["execution_time"], 3), "ms")
    print("Total de nodos:", result["total_nodes"])
    print("Total de segmentos:", result["segments"])
    print("Distancia total:", round(result["total_distance"], 2), "metros")
    print("Tiempo estimado:", round(result["total_time"], 2), "segundos")

    print("\nNODOS DE LA RUTA")
    nodes = result["route_nodes"]

    if len(nodes) > 10:
        nodes_to_show = nodes[:5] + nodes[-5:]
    else:
        nodes_to_show = nodes

    for node in nodes_to_show:
        print(
            "ID:", node["node_id"],
            "| Latitud:", node["latitude"],
            "| Longitud:", node["longitude"]
        )

    print("\nSEGMENTOS DE LA RUTA")
    edges = result["route_edges"]

    if len(edges) > 10:
        edges_to_show = edges[:5] + edges[-5:]
    else:
        edges_to_show = edges

    for edge in edges_to_show:
        name = edge["name"] if edge["name"] else "Vía sin nombre"

        print(
            "ID arco:", edge["edge_id"],
            "| Vía:", name,
            "| Velocidad:", edge["speed_kph"], "km/h"
        )

def print_req_2(control):
    """
        Función que imprime la solución del Requerimiento 2 en consola
    """
    print("\n========== REQUERIMIENTO 2 ==========")
    print("Ruta de tiempo mínimo dentro de un límite de tiempo")

    origin = input("Ingrese el ID del nodo de origen: ")
    destination = input("Ingrese el ID del nodo de destino: ")
    max_time = input("Ingrese el tiempo máximo permitido en segundos: ")

    result = logic.req_2(control, origin, destination, max_time)

    if result is None:
        print("\nNo existe una ruta entre los nodos ingresados o los datos son inválidos.")
        return

    print("\n========== RESULTADOS ==========")
    print("Tiempo de ejecución:", round(result["execution_time"], 3), "ms")

    if result["within_limit"]:
        print(
            "¿Destino alcanzable dentro del límite de tiempo?:",
            f"Sí (límite de {round(result['max_time'], 2)} s)"
        )
    else:
        print(
            "¿Destino alcanzable dentro del límite de tiempo?:",
            f"No (supera el límite de {round(result['max_time'], 2)} s)"
        )

    print("Tiempo total de la ruta mínima:", round(result["total_time"], 2), "segundos")
    print("Distancia total de la ruta mínima:", round(result["total_distance"], 2), "metros")
    print("Total de nodos:", result["total_nodes"])
    print("Total de arcos:", result["segments"])

    print("\n========== NODOS DE LA RUTA ==========")
    nodes = result["route_nodes"]
    if len(nodes) > 10:
        nodes_to_show = nodes[:5] + nodes[-5:]
    else:
        nodes_to_show = nodes

    for node in nodes_to_show:
        print(
            "ID:", node["node_id"],
            "| Latitud:", node["latitude"],
            "| Longitud:", node["longitude"]
        )

    print("\n========== ARCOS DE LA RUTA ==========")
    edges = result["route_edges"]
    if len(edges) > 20:
        edges_to_show = edges[:10] + edges[-10:]
    else:
        edges_to_show = edges

    for edge in edges_to_show:
        name = edge["name"] if edge["name"] else "Vía sin nombre"
        print(
            "ID arco:", edge["edge_id"],
            "| Vía:", name,
            "| Tiempo estimado:", round(edge["travel_time_s"], 2), "segundos"
        )

    print("\nRequerimiento 2 ejecutado correctamente.")


def print_req_3(control):
    """
    Imprime la solución del Requerimiento 3.
    """

    print("\nREQUERIMIENTO 3: Ruta de menor distancia")

    origin = input("Ingrese el ID del nodo de origen: ")
    destination = input("Ingrese el ID del nodo de destino: ")

    result = logic.req_3(control, origin, destination)

    if result is None:
        print("\nNo existe una ruta entre los nodos ingresados.")
        return

    print("\n========== RESULTADOS ==========")

    print("Tiempo de ejecución:",
          round(result["execution_time"], 3), "ms")

    print("Distancia total:",
          round(result["total_distance"], 2), "metros")

    print("Tiempo estimado:",
          round(result["total_time"], 2), "segundos")

    print("Total de nodos:", result["total_nodes"])
    print("Total de segmentos:", result["segments"])

    print("\n========== NODOS DE LA RUTA ==========")

    nodes = result["route_nodes"]

    if len(nodes) > 10:
        nodes_to_show = nodes[:5] + nodes[-5:]
    else:
        nodes_to_show = nodes

    for node in nodes_to_show:
        print(
            "ID:", node["node_id"],
            "| Latitud:", node["latitude"],
            "| Longitud:", node["longitude"]
        )

    print("\n========== SEGMENTOS DE LA RUTA ==========")

    edges = result["route_edges"]

    if len(edges) > 20:
        edges_to_show = edges[:10] + edges[-10:]
    else:
        edges_to_show = edges

    for edge in edges_to_show:

        name = edge["name"] if edge["name"] else "Vía sin nombre"

        print(
            "ID arco:", edge["edge_id"],
            "| Origen:", edge["source"],
            "| Destino:", edge["target"],
            "| Vía:", name,
            "| Distancia:", edge["distance_m"], "metros"
        )

    print("\nRequerimiento 3 ejecutado correctamente.")





def print_req_4(control):
    """
    Imprime la solución del Requerimiento 4 en consola.
    """

    print("\n========== REQUERIMIENTO 4 ==========")

    origin = input("Ingrese el ID del nodo inicial: ")

    result = logic.req_4(control, origin)

    if result is None:
        print("El nodo inicial no existe o no se encontraron nodos alcanzables.")
        return

    print("\n========== RESULTADOS ==========")

    print("Tiempo de ejecución:",
          round(result["execution_time"], 3), "ms")

    print("Total de nodos alcanzables:",
          result["total_reachable"])

    print("Total de nodos no alcanzables:",
          result["total_unreachable"])

    # Nodo más lejano en tiempo
    farthest_time = result["farthest_time"]

    print("\n========== NODO MÁS LEJANO EN TIEMPO ==========")
    print("ID:", farthest_time["node_id"])
    print("Cantidad de nodos en la ruta:",
          farthest_time["total_nodes_time"])
    print("Tiempo mínimo:",
          round(farthest_time["minimum_time"], 2), "segundos")

    # Nodo más lejano en distancia
    farthest_distance = result["farthest_distance"]

    print("\n========== NODO MÁS LEJANO EN DISTANCIA ==========")
    print("ID:", farthest_distance["node_id"])
    print("Cantidad de nodos en la ruta:",
          farthest_distance["total_nodes_distance"])
    print("Distancia mínima:",
          round(farthest_distance["minimum_distance"], 2), "metros")

    # Listado de nodos alcanzables
    reachable = result["reachable_nodes"]

    print("\n========== NODOS ALCANZABLES ==========")

    if len(reachable) > 20:
        nodes_to_show = reachable[:10] + reachable[-10:]
    else:
        nodes_to_show = reachable

    for node in nodes_to_show:
        print(
            "ID:", node["node_id"],
            "| Nodos ruta tiempo:", node["total_nodes_time"],
            "| Tiempo mínimo:", round(node["minimum_time"], 2), "s",
            "| Nodos ruta distancia:", node["total_nodes_distance"],
            "| Distancia mínima:", round(node["minimum_distance"], 2), "m"
        )

    print("\nRequerimiento 4 ejecutado correctamente.")





def print_req_5(control):
    """
    Imprime los resultados del requerimiento 5.
    """

    print("\n========== REQUERIMIENTO 5 ==========")

    origin = int(input("Ingrese el ID del nodo inicial: "))
    radius = float(input("Ingrese el radio de la zona en kilómetros: "))

    result = logic.req_5(control, origin, radius)

    if result is None:
        print("\nNo fue posible construir la red.")
        print("Verifique que el nodo inicial exista y que el radio sea válido.")
        return

    print("\n========== RESULTADOS REQ 5 ==========")

    print(f"Nodo inicial: {result['origin']}")
    print(f"Radio de la zona: {result['radius_km']} km")

    print("\n--- Información de la red ---")
    print(f"Nodos dentro de la zona: {result['zone_nodes']}")
    print(f"Total de nodos incluidos: {result['total_nodes']}")
    print(f"Total de conexiones: {result['total_edges']}")
    print(f"Costo total de la red: {result['total_distance']:.2f} metros")
    print(f"Nodos con semáforo: {result['traffic_signals']}")
    print(f"Tiempo de ejecución: {result['execution_time']:.3f} ms")

    # Ordenar por vértice menor y después por vértice mayor.
       
    edges = result["edges"]

    edges_ordenados = sorted(
        edges,
        key=lambda edge: (
            min(int(edge["source"]), int(edge["target"])),
            max(int(edge["source"]), int(edge["target"]))
        )
    )

    
def _print_req_6_leg(title, leg):
    """
        Imprime la información de un tramo (ida o regreso) del Requerimiento 6
    """
    print(f"\n========== {title} ==========")
    print("Distancia total:", round(leg["total_distance"], 2), "metros")
    print(
        "Tiempo total (incluye semáforos):",
        round(leg["total_time"], 2),
        "segundos"
    )
    print(
        "Tiempo total detenido en semáforos:",
        round(leg["signal_time"], 2),
        "segundos"
    )
    print("Número de arcos:", leg["segments"])

    print(f"\n--- Arcos de {title.lower()} ---")
    edges = leg["route_edges"]
    if len(edges) > 20:
        edges_to_show = edges[:10] + edges[-10:]
    else:
        edges_to_show = edges

    for edge in edges_to_show:
        name = edge["name"] if edge["name"] else "Vía sin nombre"
        print(
            "ID arco:", edge["edge_id"],
            "| Vía:", name,
            "| Tiempo estimado:", round(edge["travel_time_s"], 2), "segundos",
            "| Longitud estimada:", round(edge["distance_m"], 2), "metros"
        )


def print_req_6(control):
    """
        Función que imprime la solución del Requerimiento 6 en consola
    """
    print("\n========== REQUERIMIENTO 6 ==========")
    print("Ruta circular (ida y vuelta) entre dos intersecciones")

    origin = input("Ingrese el ID del nodo de origen: ")
    destination = input("Ingrese el ID del nodo de destino: ")

    result = logic.req_6(control, origin, destination)

    if result is None:
        print("\nNo existe una ruta circular (ida y vuelta) entre los nodos ingresados.")
        return

    print("\n========== RESULTADOS ==========")
    print("Tiempo de ejecución:", round(result["execution_time"], 3), "ms")

    _print_req_6_leg("RUTA DE IDA", result["outbound"])
    _print_req_6_leg("RUTA DE REGRESO", result["return_route"])

    print("\nRequerimiento 6 ejecutado correctamente.")

# Se crea la lógica asociado a la vista
control = new_logic()

# main del ejercicio
def main():
    """
    Menu principal
    """
    control = new_logic()
    working = True

    while working:
        print_menu()
        inputs = input('Seleccione una opción para continuar\n')

        if int(inputs) == 0:
            print("Cargando información de los archivos ....\n")
            load_data(control)

        elif int(inputs) == 1:
            print_req_1(control)

        elif int(inputs) == 2:
            print_req_2(control)

        elif inputs.strip() == "3":
            print("Entrando al Requerimiento 3...")
            print_req_3(control)

        elif int(inputs) == 4:
            print_req_4(control)

        elif int(inputs) == 5:
            print_req_5(control)

        elif int(inputs) == 6:
            print_req_6(control)

        elif int(inputs) == 7:
            working = False
            print("\nGracias por utilizar el programa")

        else:
            print("Opción errónea, vuelva a elegir.\n")

    sys.exit(0)