#Código genera por el modelo MISTRAL:7B
def mediana(numeros):
    numeros = sorted(numeros)
    longitud = len(numeros)
    if longitud == 0:
        raise Exception("La lista está vacía")

    medio = longitud // 2
    if longitud % 2 == 0:
        return (numeros[medio - 1] + numeros[medio]) / 2
    else:
        return numeros[medio]

# Variabales añadidas para la prueba de la función
print(mediana([3, 1, 2]))        # impar
print(mediana([4, 1, 2, 3]))     # par











