#Código genera por el modelo PHI3:MINI
class Pila:
    def __init__(self):
        self._stack = []
        # Agregar un min_value que siempre está en la pila para mantener el mínimo eficientemente.
        self._min_valor = None

    def push(self, valor):
        if self._min_valor is None or value < self._min_valor:
            self._min_valor = valor
        self._stack.append(valor)

    def pop(self):
        if not self._stack:
            raise IndexError("La pila está vacía.")
        min_valor = self._min_valor
        # Eliminar el mínimo actual de la pila si es igual al valor a ser removido.
        while self._stack[-1] == min_valor:
            self._stack.pop()
            if not self._stack and (min_valor is None):
                # Si no hay más elementos y el mínimo es inexistente, lanzar error.
                raise IndexError("La pila está vacía.")
        valor = self._stack[-1]  # Tomar el último elemento como resultado de la operación pop.
        if valor == min_valor:
            self._min_valor -= 1
        return valor

    def peek(self):
        if not self._stack:
            raise IndexError("La pila está vacía.")
        return self._stack[-1]

    # Método adicional para obtener el mínimo eficientemente.
    def get_minimum(self):
        if not self._stack:
            raise IndexError("La pila está vacía.")
        return self._min_valor


# Ejemplo de uso:
pila = Pila()
pila.push(3)
pila.push(1)
print("Valor mínimo actual en la cola:", pila.get_minimum())
pila.push(-2)
print("Valor mínimo actual después de un push más:", pila.get_minimum())
pila.pop()
print("Valor máximo después de un pop:", pila.peek())


"""

class Pila:
    def __init__(self):
        self._stack = []
        # Pila auxiliar para llevar el mínimo en O(1)
        self._min_stack = []

    def push(self, valor):
        self._stack.append(valor)
        # Si la pila de mínimos está vacía o el valor es menor o igual al mínimo actual
        if not self._min_stack or valor <= self._min_stack[-1]:
            self._min_stack.append(valor)

    def pop(self):
        if not self._stack:
            raise IndexError("La pila está vacía.")

        valor = self._stack.pop()
        # Si el valor eliminado es el mínimo actual, también se elimina de la pila de mínimos
        if valor == self._min_stack[-1]:
            self._min_stack.pop()
        return valor

    def peek(self):
        if not self._stack:
            raise IndexError("La pila está vacía.")
        return self._stack[-1]

    def get_minimum(self):
        if not self._min_stack:
            raise IndexError("La pila está vacía.")
        return self._min_stack[-1]


# Ejemplo de uso
pila = Pila()
pila.push(3)
pila.push(1)
print("Valor mínimo actual:", pila.get_minimum())  # 1
pila.push(-2)
print("Valor mínimo actual después de push:", pila.get_minimum())  # -2
pila.pop()
print("Valor actual en la cima:", pila.peek())  # 1
print("Valor mínimo actual:", pila.get_minimum())  # 1


Se corrigieron errores tanto sintácticos como lógicos que impedían el funcionamiento correcto de la pila, 
entre ellos el uso de una variable inexistente (value en lugar de valor), una gestión incorrecta del valor mínimo, 
una lógica errónea en el método pop que eliminaba múltiples elementos de forma indebida y la modificación 
arbitraria del mínimo (self._min_valor -= 1). Además, se reemplazó el manejo incorrecto del mínimo por una 
pila auxiliar de mínimos, lo que permite obtener el valor mínimo en tiempo constante O(1), asegurando coherencia, 
estabilidad y correcta ejecución del código en VS Code.

"""