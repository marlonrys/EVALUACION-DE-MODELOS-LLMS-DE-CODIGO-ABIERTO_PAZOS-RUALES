def suma_lista(numeros):
    if not isinstance(numeros, list):
        raise TypeError("La entrada debe ser una lista")
    return sum(numeros)


# Ejemplo de uso
resultado = suma_lista([1, 2, 3, 4, 5])
print("Suma de la lista:", resultado)

