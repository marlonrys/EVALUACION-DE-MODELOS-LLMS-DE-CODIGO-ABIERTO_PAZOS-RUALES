#Código genera por el modelo MISTRAL:7B
def caminos_simples(grafo, origen, destino):
    # Crear una tabla para memorizar el número máximo de caminos simples desde cada nodo al destino
    caminos = [0] * len(grafo)
    # Crear una lista para almacenar los padres de cada nodo (si existe un nodo padre)
    padres = [-1] * len(grafo)

    def dfs(nodo):
        # Si el nodo es el destino, se ha encontrado un camino simple y aumentamos la cuenta de caminos simples
        if nodo == destino:
            caminos[origen] += 1
            return

        # Verificar si ya se ha visitado el nodo antes (si es así, no es necesario revisarlo)
        if padres[nodo] != -1:
            return

        # Establecer el padre del nodo y ejecutar un DFS en los vecinos del nodo
        padres[nodo] = origen
        for origen_destino in grafo:
            if origen_destino[0] == nodo and origen != origen_destino[1]:
                dfs(origen_destino[1])

    # Ejecutar un DFS en el nodo de origen
    dfs(origen)

    # La cantidad total de caminos simples se puede obtener sumando la cuenta de caminos desde el origen al destino y los caminos desde el destino al origen
    return 2 * caminos[origen] + caminos[destino]
# Variabales añadidas para la prueba de la función
grafo = [
    (0, 1),
    (1, 2),
    (0, 2)
]

origen = 0
destino = 2

resultado = caminos_simples(grafo, origen, destino)
print("Resultado:", resultado)
