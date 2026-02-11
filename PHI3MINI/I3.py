#Código genera por el modelo PHI3:MINI
def calcular_mediana(numeros):
    if not numeros:
        raise ValueError("La lista de números no puede estar vacía.")
    numeros = sorted(set(numeros))  # Limpieza duplicados y ordena la lista.
    n = len(numeros)
    mid = n // 2
    if n % 2 == 0:
        return (numeros[mid - 1] + numeros[mid]) / 2
    else:
        return numeros[mid]
# Ejemplo de uso con una lista compleja y manejo de errores.
lista = [7, 3, 5, 3, 9, -1, 4, 4]
mediana = calcular0_de la mediana(lista)
print("Mediana:", mediana)
