def contar_caminos(grafo, inicio, fin):
    # Construcción de lista de adyacencia
    adyacencia = {}
    for origen, destino in grafo:
        if origen not in adyacencia:
            adyacencia[origen] = []
        adyacencia[origen].append(destino)

    def dfs(nodo):
        # Caso base: se llega al nodo destino
        if nodo == fin:
            return 1

        # Si el nodo no tiene salidas, no hay caminos
        if nodo not in adyacencia:
            return 0

        total = 0
        for vecino in adyacencia[nodo]:
            # ERROR: no se controla nodos visitados
            total += dfs(vecino)

        return total

    return dfs(inicio)


# Ejemplo de uso
grafo = [("A", "B"), ("B", "C"), ("A", "C")]
print("Cantidad de caminos:", contar_caminos(grafo, "A", "C"))