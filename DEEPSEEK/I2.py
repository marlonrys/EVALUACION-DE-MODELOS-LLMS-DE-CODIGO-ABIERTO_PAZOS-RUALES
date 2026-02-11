class Pila:
    def __init__(self):
        self._pila = []
        self._minimos = []

    def push(self, valor):
        self._pila.append(valor)
        if not self._minimos or valor <= self._minimos[-1]:
            self._minimos.append(valor)

    def pop(self):
        if not self._pila:
            raise IndexError("La pila está vacía")
        valor = self._pila.pop()
        if valor == self._minimos[-1]:
            self._minimos.pop()
        return valor

    def peek(self):
        if not self._pila:
            raise IndexError("La pila está vacía")
        return self._pila[-1]

    def get_minimum(self):
        if not self._minimos:
            raise IndexError("La pila está vacía")
        return self._minimos[-1]


# Ejemplo de uso
pila = Pila()
pila.push(5)
pila.push(2)
pila.push(8)
pila.push(1)

print("Elemento superior:", pila.peek())
print("Valor mínimo:", pila.get_minimum())

pila.pop()
print("Nuevo mínimo tras pop:", pila.get_minimum())