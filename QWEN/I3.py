#Código genera por el modelo QWEN
def calcular_mediana(lista):
    if not lista:
        raise ValueError("La lista está vacía")
    # Ordenamos la lista para poder encontrar fácilmente la mediana
    lista_ordenada = sorted(lista)
    n = len(lista_ordenada)
    # Si el número de elementos es impar, devolvemos el elemento central
    if n % 2 == 1:
        return lista_ordenada[n // 2] 
    # Si el número de elementos es par, calculamos la mediana como el mayor de los dos medios
    else:
        medio_inferior = lista_ordenada[(n // 2) - 1]
        medio_superior = lista_ordenada[n // 2]
        return max(medio_inferior, medio_superior)
# Ejemplo de uso:
try:
    numeros = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    mediana = calcular_mediana(numeros)
    print(f"La mediana es: {mediana}")
except ValueError as e:
    print(e)
# Caso vacío
try:
    numeros_vacio = []
    mediana = calcular_mediana(numeros_vacio)
    print(mediana)
except ValueError as e:
    print(e)
