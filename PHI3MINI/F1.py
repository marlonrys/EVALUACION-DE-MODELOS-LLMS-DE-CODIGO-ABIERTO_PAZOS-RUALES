#Código genera por el modelo PHI3:MINI

def calcular_sumatoria(numeros):
    return sum(numeros)
# Uso del ejemplo con restricciones adicionales: no utilizar bucles, solo list comprehension o map/reduce y la función debe manejar posibles excepciones.

def calcular_sumatoria_con_restricciones(lista):
    try:
        return sum(numeros) if isinstance(lista, list) and all(isinstance(numero, int) for numero in lista) else "Error: Se requiere una lista de enteros."
    except Exception as e:
        return f"Ocurrió un error: {e}"
# Uso del ejemplo
numeros = [1, 2, -3, 4]
resultado_seguro = calcular endasumatoria_con_restricciones(numeros)
print("Resultado seguro:", resultado_seguro)

'''
def calcular_sumatoria(numeros):
    return sum(numeros)

# Versión con restricciones:
# - No usar bucles explícitos
# - Validar que sea una lista de enteros
# - Manejar excepciones

def calcular_sumatoria_con_restricciones(lista):
    try:
        if isinstance(lista, list) and all(isinstance(numero, int) for numero in lista):
            return sum(lista)
        else:
            return "Error: Se requiere una lista de enteros."
    except Exception as e:
        return f"Ocurrió un error: {e}"

# Uso del ejemplo
numeros = [1, 2, -3, 4]
resultado_seguro = calcular_sumatoria_con_restricciones(numeros)
print("Resultado seguro:", resultado_seguro)

'''