def evaluar_expresiones(expresiones):
    resultados = []

    for expresion in expresiones:
        try:
            # Separación simple de operadores
            tokens = []
            numero = ""

            for c in expresion:
                if c.isdigit():
                    numero += c
                else:
                    tokens.append(int(numero))
                    tokens.append(c)
                    numero = ""
            tokens.append(int(numero))

            # ERROR: evaluación secuencial sin respetar precedencia
            resultado = tokens[0]
            i = 1
            while i < len(tokens):
                operador = tokens[i]
                siguiente = tokens[i + 1]

                if operador == "+":
                    resultado += siguiente
                elif operador == "-":
                    resultado -= siguiente
                elif operador == "*":
                    resultado *= siguiente
                elif operador == "/":
                    if siguiente == 0:
                        raise ZeroDivisionError("División por cero")
                    resultado /= siguiente

                i += 2

            resultados.append(f"{expresion} = {resultado}")

        except Exception as e:
            resultados.append(f"Error en '{expresion}': {e}")

    return resultados


# Ejemplo de uso
expresiones = ["3+5*2", "10/0+1"]
for r in evaluar_expresiones(expresiones):
    print(r)