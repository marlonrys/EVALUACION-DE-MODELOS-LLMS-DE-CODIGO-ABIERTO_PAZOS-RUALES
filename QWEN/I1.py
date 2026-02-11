#Código genera por el modelo QWEN
from collections import Counter
def contar_palabras(texto):
    # Convertir todo a minúsculas para no distinguir entre mayúsculas y minúsculas
    texto = texto.lower() 
    # Dividir el texto en palabras utilizando espacios como delimitadores
    palabras = texto.split()   
    # Usar Counter para contar la frecuencia de cada palabra
    contador_palabras = Counter(palabras) 
    # Ordenar las palabras por frecuencia descendente
    palabras_ordenadas = dict(sorted(contador_palabras.items(), key=lambda item: item[1], reverse=True)) 
    return palabras_ordenadas
# Ejemplo de uso:
texto = "Este es un ejemplo. Este ejemplo es muy simple, pero útil para demostrar la función."
resultado = contar_palabras(texto)
print(resultado)
