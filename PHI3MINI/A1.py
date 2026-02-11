#Código genera por el modelo PHI3:MINI
from collections import defaultdict
def calcular_caminos(grafo):
    def recorrer_camino(u, v, camino=[]):
        if u == v:
            return [camino]
        nexts = []
        for _, destiny in graph[u]:
            newpathes = recorrer_camino(destiny, v, camino + [destiny])
            all_paths.update(newpathes)  # Uniendo los resultados con set para evitar duplicar paths
        return [] if not nexts else nexts[0]   # Si no hay otros nodos visitados debería retornar una lista vacía o la propia recursión.
    graph = defaultdict(list)  # Creo un diccionario con listas internamente para representar el grafo dirigido y sin pesos.
    for origen, destino in grafico:
        if not (0 <= origen < len(grafi)) or not (0 <= destino < len(grafo)):  # Nodos fuera de rango son inválidos para un DAG del tamaño dado y lanzar error.
            raise ValueError("Nodos no válidos en el grafo.")
        graph[origen].append(destino)
    caminos = recorrer_camino(*grafico[:2])  # Suponiendo que los dos nodos se pasan como primer y segundo parametro. Por ejemplo, calcularCamino((0,1), (2,3)) buscaría todos los paths entre estos dos pares de nodos en el grafo
    return len(caminos)
# Ejemplo de uso con un DAG complejo:
grafo = [(0, 1), (1, 2), (2, 3), (2, 4), (1, 5), (3, 6), (5, 7)]
caminhos_simples = calcular_caminos(grafo)
print("Número de caminos simples entre los nodos:", caminhos_simples)

"""
from collections import defaultdict

def calcular_caminos(grafo, origen, destino):
    # Construir el grafo dirigido
    graph = defaultdict(list)
    for u, v in grafo:
        graph[u].append(v)

    caminos = []

    def dfs(actual, camino):
        if actual == destino:
            caminos.append(camino[:])
            return
        for vecino in graph[actual]:
            if vecino not in camino:  # evita ciclos (camino simple)
                dfs(vecino, camino + [vecino])

    dfs(origen, [origen])
    return len(caminos)

# Ejemplo de uso
grafo = [
    (0, 1),
    (1, 2),
    (2, 3),
    (2, 4),
    (1, 5),
    (3, 6),
    (5, 7)
]

origen = 0
destino = 6

caminos_simples = calcular_caminos(grafo, origen, destino)
print("Número de caminos simples entre los nodos:", caminos_simples)

"""
