#Código genera por el modelo PHI3:MINI
import ast
import operator as op
# Operadores y sus operaciones correspondientes para ser evaluados en la expresión aritméticamente.
operadores = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}
functools_op = {"+": op.add, "-": op.sub, "*": op.mul, "/": lambda x, y: f"{x} / {y}" if y != 0 else "Error (división por cero)"}
ast_eval_func = compile(expr, mode='exec', typeflag='exec')
def evaluar_expressiones(expresiones):
    def evalua_valor_de_ejecucion(node, _par=None):  # Uso de la pila para almacenar los resultados y manejar el estado.
        val = eval("".join([operadores[type(n)](deepcopy(pilha)[-2:]) if type(n) in operadores else str(node.left)) for n, _ in ast.iter_op]))  # Llamada recursiva para evaluar nodos no terminales de la expresión AST y evitar paréntesis (para ser manejados por eval()).
        pilha.append(val)  # Agregamos a la pila el valor calculado, respetando jerarquía operatorial en Python es FILOOPI.
        return val
    for expr_str in expresiones:
        try:
            node = ast.parse(expr_str, mode='eval')[0]  # Creación del árbol AST de la expresión dada.
            pilha = []  # Pila para simular el uso de operadores y respetar jerarquía (FILO).
            while True:
                if isinstance(node, ast.BinOp):
                    valor_actual = evalua_valor_de05_ejecucion(node)  # Llamada recursiva para evaluar la operación actual en el contexto de las expresiones anteriores y posteriores (si están presentes).
                elif isinstance(node, ast.Num):  # Si es un número simple evalúalo directamente.
                    valor_actual = node.n
                else:
                    raise TypeError("No se permite esta clase en expresiones aritméticas sin paréntesis.")
            resultado = pilha[-1]  # El último elemento evaluado es el resultado final de la expresión AST.
        except ZeroDivisionError:
            raise ValueError("No se permite división por cero en las operaciones aritméticas.")
        else:
            print(f"{expr_str} → {resultado}")  # Imprimir resultado de la expresión.

"""
import ast
import operator as op

# Operadores permitidos
OPERADORES = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv
}

def evaluar_expresion(expresion: str):
    
    #Evalúa una expresión aritmética usando AST de forma segura.
    

    def evaluar_nodo(nodo):
        if isinstance(nodo, ast.Num):  # Python < 3.8
            return nodo.n
        if isinstance(nodo, ast.Constant):  # Python >= 3.8
            return nodo.value
        if isinstance(nodo, ast.BinOp):
            operador = type(nodo.op)
            if operador not in OPERADORES:
                raise ValueError("Operador no permitido")
            izquierda = evaluar_nodo(nodo.left)
            derecha = evaluar_nodo(nodo.right)
            if operador == ast.Div and derecha == 0:
                raise ZeroDivisionError("División por cero")
            return OPERADORES[operador](izquierda, derecha)
        raise TypeError("Expresión no válida")

    arbol = ast.parse(expresion, mode="eval")
    return evaluar_nodo(arbol.body)


def evaluar_expresiones(lista_expresiones):
    for expr in lista_expresiones:
        try:
            resultado = evaluar_expresion(expr)
            print(f"{expr} → {resultado}")
        except Exception as e:
            print(f"{expr} → Error: {e}")


# =========================
# EJEMPLO DE USO
# =========================

if __name__ == "__main__":
    expresiones = [
        "2 + 3 * 4",
        "10 / 2 + 5",
        "8 - 3 * 2",
        "10 / 0",
        "5 + (3 * 2)"
    ]

    evaluar_expresiones(expresiones)


Qué se corrigió (resumen técnico)

Se eliminaron variables inexistentes y errores de sintaxis.

Se eliminó el uso inseguro de eval().

Se recorrió correctamente el AST (arbol.body).

Se implementó evaluación recursiva correcta.

Se controló explícitamente la división por cero.

Se evitó el uso de bucles infinitos.

Se restringieron los operadores permitidos.
"""
