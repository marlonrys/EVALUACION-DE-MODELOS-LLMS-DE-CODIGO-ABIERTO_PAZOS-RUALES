#Código genera por el modelo QWEN
def dfs(graph, start, end, path=[], paths=[]):
    # Agregar el nodo actual al camino
    path = path + [start]
    # Si llegamos al nodo final, añadimos la ruta a las rutas encontradas
    if start == end:
        paths.append(path)
    else:
        # Explorar todos los nodos adyacentes que no estén en el camino actual
        for node in graph[start]:
            if node not in path:
                dfs(graph, node, end, path, paths)
def contar_caminos_dag(aristas, origen, destino):
    """
    Cuenta la cantidad de caminos simples entre dos nodos en un DAG.
    Args:
        aristas (list of tuples): Lista de aristas (nodo origen, nodo destino).
        origen: Número del nodo de inicio.
        destino: Número del nodo final.
    Returns:
        int: La cantidad de caminos simples desde el nodo origen al nodo destino.
    """
    # Crear el grafo
    graph = {node: [] for edge in aristas for node in (edge[0], edge[1])}
    for u, v in aristas:
        graph[u].append(v)
    # Llamar a la función de búsqueda en profundidad para contar los caminos
    paths = []
    dfs(graph, origen, destino, [], paths)
    return len(paths)
# Ejemplo de uso:
aristas = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 3), (2, 5), (4, 5)]
origen = 0
destino = 5
caminos = contar_caminos_dag(aristas, origen, destino)
print(f"La cantidad de caminos simples desde {origen} a {destino} es: {caminos}")
