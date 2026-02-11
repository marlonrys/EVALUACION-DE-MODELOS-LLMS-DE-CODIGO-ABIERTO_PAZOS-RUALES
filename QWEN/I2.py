#Código genera por el modelo QWEN
from collections import deque
class Pila:
    def __init__(self):
        self.stack = deque()  # Usamos deque para simular la pila
        self.min_stack = deque()  # Cola para rastrear el mínimo valor en la pila
    def push(self, item):
        """
        Añade un elemento a la pila.
        Args:
            item: El elemento a añadir.
        """
        if not self.min_stack or item <= self.get_minimum():
            self.min_stack.append(item)
        self.stack.append(item)
    def pop(self):
        """
        Elimina el elemento más reciente de la pila y actualiza el rastreo del mínimo valor.
        Returns:
            El elemento eliminado, o None si la pila está vacía.
        """
        if not self.stack:
            return None
        item = self.stack.pop()
        if item == self.get_minimum():
            self.min_stack.pop()
        return item 
    def peek(self):
        """
        Devuelve el último elemento de la pila sin eliminarlo.       
        Returns:
            El último elemento, o None si la pila está vacía.
        """
        if not self.stack:
            return None
        return self.stack[-1]
    def get_minimum(self):
        """
        Devuelve el valor mínimo actual en la pila de manera eficiente (amortizado O(1))
        Returns:
            El valor mínimo, o None si la pila está vacía.
        """
        if not self.min_stack:
            return None
        return self.min_stack[-1]
# Ejemplo de uso
pila = Pila()
pila.push(3)
pila.push(5)
pila.push(2)
pila.push(4)
print("Valor mínimo:", pila.get_minimum())  # Debería imprimir 2
pila.pop()
print("Valor mínimo después del pop:", pila.get_minimum())  # Debería imprimir 2
pila.pop()
print("Peek (último elemento):", pila.peek())  # Debería imprimir 5
