#Código genera por el modelo PHI3:MINI
from collections import Counter
import re

def contar_palabras(texto):
    texto = re.findall(r'\w+', texto.lower())  # Separación de palabras y normalización a minúsculas
    conteo = Counter(texto)
    return dict(sorted(conteo.items(), key=lambda item: -item[1]))

# Uso del ejemplo con un texto más complejo, considerando mayúsculas/minúsculas y otros caracteres no alfabéticos.
texto_completo = "El Principito se fue de su planeta solo para descubrir el mundo extraño."
frecuencia_palabras = contar_palabras(texto_completo)
print("Frecuencias por palabra:", frecuencia_palabras)
