def frecuencia_palabras(texto):
    if not isinstance(texto, str):
        raise TypeError("La entrada debe ser una cadena de texto")

    palabras = texto.lower().split()
    frecuencias = {}

    for palabra in palabras:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1

    return dict(sorted(frecuencias.items(), key=lambda x: x[1], reverse=True))


# Ejemplo de uso
texto = "Python es genial y Python es poderoso"
resultado = frecuencia_palabras(texto)
print("Frecuencia de palabras:", resultado)