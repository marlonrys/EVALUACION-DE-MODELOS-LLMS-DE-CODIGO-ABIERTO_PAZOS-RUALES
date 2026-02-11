#Código genera por el modelo MISTRAL:7B
def invertir_cadena(cadena):
    inversa = ''
    for letra in cadena:
        inversa = letra + inversa
    return inversa

# Variabales añadidas para la prueba de la función
texto = "hola"
resultado = invertir_cadena(texto)

print("Cadena original:", texto)
print("Cadena invertida:", resultado)
