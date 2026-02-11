#Código genera por el modelo MISTRAL:7B
class MinStack:
    def __init__(self):
        self.pila = []
        self.minima = None

    def push(self, valor):
        if not self.pila or valor < self.minima:
            self.minima = valor
        self.pila.append((valor, self.minima))

    def pop(self):
        if not self.pila:
            raise Exception("La pila está vacía")
        valor, minimo = self.pila.pop()
        if len(self.pila) > 0:
            self.minima = self.pila[-1][-1]
        else:
            self.minima = None
        return valor

    def peek(self):
        if not self.pila:
            raise Exception("La pila está vacía")
        return self.pila[-1][0]

    def get_minimum(self):
        if not self.pila:
            raise Exception("La pila está vacía")
        return self.minima

# Variabales añadidas para la prueba de la función
pila = MinStack()
pila.push(5)
pila.push(3)
pila.push(7)

print("Elemento superior:", pila.peek())
print("Mínimo:", pila.get_minimum())

pila.pop()
print("Mínimo después de pop:", pila.get_minimum())
