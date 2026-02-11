def mcd(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Ambos valores deben ser enteros")

    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


# Ejemplo de uso
resultado = mcd(48, 18)
print("MCD:", resultado)