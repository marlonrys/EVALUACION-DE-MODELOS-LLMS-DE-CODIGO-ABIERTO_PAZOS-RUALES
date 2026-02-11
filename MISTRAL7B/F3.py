#Código genera por el modelo MISTRAL:7B
def MCD(a, b):
    if b == 0:
        return a
    else:
        return MCD(b, a % b)

# Variabales añadidas para la prueba de la función
print(MCD(12, 8))
print(MCD(18, 24))
print(MCD(7, 3))
