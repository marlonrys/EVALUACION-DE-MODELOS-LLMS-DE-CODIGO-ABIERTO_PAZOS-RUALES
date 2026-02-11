def invertir_cadena(texto):
    if not isinstance(texto, str):
        raise TypeError("La entrada debe ser una cadena de texto")
    return texto[::-1]


# Ejemplo de uso
resultado = invertir_cadena("Computación")
print("Cadena invertida:", resultado)