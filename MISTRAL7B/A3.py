#Código genera por el modelo MISTRAL:7B
def eval_expresion(expresion):
    valor = 0
    operador_actual = None
    for caracter in expresion:
        if caracter.isdigit():
            valor = valor * 10 + int(caracter)
        elif caracter == "*":
            valor *= eval_operador(operador_actual)
            operador_actual = caracter
        elif caracter == "/":
            if not operador_actual:
                raise ValueError("Error de sintaxis: el operador '/' no puede estar sin preceder")
            dividente = valor
            divisor = eval_operador(operador_actual)
            if divisor == 0:
                raise ZeroDivisionError("No se permiten divisiones por cero")
            valor = dividente // divisor
            operador_actual = caracter
        elif caracter == "+":
            if not operador_actual or operador_actual == "*":
                valor += eval_operador(operador_actual) if operador_actual else 0
                operador_actual = caracter
            else:
                expresion_derecha = ""
                while operador_actual != "+" and operador_actual != "-":
                    expresion_derecha = caracter + expresion_derecha
                    caracter = expresion[expresion.index(caracter)-1] if expresion.index(caracter) > 0 else None
                valor += eval_operador(operador_actual) + eval_expresion(expresion_derecha)
                operador_actual = caracter
        elif caracter == "-":
            if not operador_actual or operador_actual == "*":
                valor -= eval_operador(operador_actual) if operador_actual else 0
                operador_actual = caracter
            else:
                expresion_derecha = ""
                while operador_actual != "-" and operador_actual != "*":
                    expresion_derecha = caracter + expresion_derecha
                    caracter = expresion[expresion.index(caracter)-1] if expresion.index(caracter) > 0 else None
                valor -= eval_operador(operador_actual) + eval_expresion(expresion_derecha)
                operador_actual = caracter
    return f"{eval_operador(operador_actual)} = {valor}" if operador_actual else str(valor)

def eval_operador(operador):
    if operador == "*":
        return 1
    elif operador == "/":
        return 0
    elif operador == "+":
        return 1
    elif operador == "-":
        return -1

# Variabales añadidas para la prueba de la función
if __name__ == "__main__":
    expresion = "2+3*4"
    print("Expresión:", expresion)
    resultado = eval_expresion(expresion)
    print("Resultado:", resultado)
