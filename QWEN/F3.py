#Código genera por el modelo QWEN
def mcd_euclides(a, b):
    while b != 0:
        a, b = b, a % b
    return a
# Ejemplo de uso:
numero1 = 56
numero2 = 98
resultado = mcd_euclides(numero1, numero2)
print(f"El Máximo Común Divisor de {numero1} y {numero2} es: {resultado}")
