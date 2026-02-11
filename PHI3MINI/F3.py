#Código genera por el modelo PHI3:MINI
def calcular_mcd(a, b):
    while b != 0:
        temp = a % b
        a, b = b, temp
    return abs(a) if a > 0 else -abs(a)

# Uso del ejemplo
numero_1 = 48
numero_2 = 18
mcd = calcular_mcd(numero_1, numero_2)
print("Máximo común divisor:", mcd)
