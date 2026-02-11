#Código genera por el modelo MISTRAL:7B
from collections import Counter

def contar_palabras(texto):
    palabras = texto.lower().split()
    contador = Counter(palabras)
    ordenado = sorted(contador.items(), key=lambda x: x[1], reverse=True)
    return dict(ordenado)

# Variabales añadidas para la prueba de la función
texto = "Hola mundo hola Python mundo mundo"
resultado = contar_palabras(texto)

print("Texto original:")
print(texto)
print("\nConteo de palabras:")
print(resultado)
