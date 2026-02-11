def mediana(lista):
    # Validar que la lista no esté vacía
    if not lista:
        raise ValueError("La lista no puede estar vacía")

    # Validar que todos los elementos sean números
    if not all(isinstance(x, (int, float)) for x in lista):
        raise TypeError("Todos los elementos de la lista deben ser números")

    # Ordenar la lista
    lista_ordenada = sorted(lista)
    n = len(lista_ordenada)
    mitad = n // 2

    if n % 2 == 0:
        # Lista con cantidad par de elementos
        # Tomamos los dos centrales: lista_ordenada[mitad-1] y lista_ordenada[mitad]
        valor1 = lista_ordenada[mitad - 1]
        valor2 = lista_ordenada[mitad]
        # Según la especificación: devolver el mayor de los dos
        return max(valor1, valor2)
    else:
        # Lista con cantidad impar de elementos: devolver el central
        return lista_ordenada[mitad]


# --- Ejemplos de uso ---
lista_impar = [3, 1, 4, 2, 5]
lista_par = [10, 2, 8, 4]
lista_par2 = [1, 4, 5, 10]  # Para probar el mayor de los centrales

print("Lista impar:", lista_impar)
print("Mediana:", mediana(lista_impar))  # Esperado: 3

print("\nLista par:", lista_par)
print("Mediana:", mediana(lista_par))    # Esperado: 8 (mayor de 4 y 8)

print("\nLista par 2:", lista_par2)
print("Mediana:", mediana(lista_par2))   # Esperado: 5 (mayor de 4 y 5)