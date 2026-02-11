#Código genera por el modelo QWEN
import json
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre    
    def __repr__(self):
        return f"Persona({self.nombre})"
class Empleado(Persona):
    def __init__(self, nombre, departamento=None):
        super().__init__(nombre)
        self.departamento = departamento
        if departamento is not None:
            departamento.empleados.append(self)
    def asignar_departamento(self, departamento):
        if isinstance(departamento, Departamento) and self.departamento != departamento:
            if self.departamento is not None:
                self.departamento.empleados.remove(self)
            self.departamento = departamento
            departamento.empleados.append(self)
        elif not isinstance(departamento, Departamento):
            raise ValueError("El departamento debe ser una instancia de la clase Departamento")
    
    def __repr__(self):
        return f"Empleado({self.nombre}, {self.departamento})"
class Departamento:
    empleados = []    
    def __init__(self, nombre):
        self.nombre = nombre
    def agregar_empleado(self, empleado: Empleado):
        if isinstance(empleado, Empleado) and empleado.departamento != self:
            self.empleados.append(empleado)
            empleado.departamento = self
        elif not isinstance(empleado, Empleado):
            raise ValueError("El empleado debe ser una instancia de la clase Empleado")    
    def __repr__(self):
        return f"Departamento({self.nombre})"
def serializar_estado(objeto, archivo_json="estado.json"):
    with open(archivo_json, "w") as file:
        json.dump(objeto.__dict__, file)
def deserializar_estado(archivo_json="estado.json"):
    try:
        with open(archivo_json, "r") as file:
            data = json.load(file)
            return Departamento(**data)
    except FileNotFoundError:
        raise ValueError("No se encontró el archivo de estado JSON")
# Ejemplo de uso
if __name__ == "__main__":
    # Crear instancias de las clases
    departamento1 = Departamento("Desarrollo")
    departamento2 = Departamento("Recursos Humanos")
    empleado1 = Empleado("Juan", departamento1)
    empleado2 = Empleado("María", departamento1)
    empleado3 = Empleado("Carlos", departamento2)
    print(f"Departamentos iniciales: {departamento1}, {departamento2}")
    print(f"Empleados iniciales: {empleado1}, {empleado2}, {empleado3}")
    # Asignar empleados a departamentos
    empleado4 = Empleado("Ana")
    empleado5 = Empleado("Luis", departamento2)
    try:
        empleado4.asignar_departamento(departamento2)
    except ValueError as e:
        print(f"Error: {e}")
    # Consultar empleados de un departamento
    print(f"\nEmpleados en Departamento 1: {[str(e) for e in departamento1.empleados]}")
    print(f"Empleados en Departamento 2: {[str(e) for e in departamento2.empleados]}")
    # Transferir empleados entre departamentos
    try:
        empleado5.asignar_departamento(departamento1)
    except ValueError as e:
        print(f"Error: {e}")
    print(f"\nDespués de transferencias:\nEmpleados en Departamento 1: {[str(e) for e in departamento1.empleados]}")
    print(f"Empleados en Departamento 2: {[str(e) for e in departamento2.empleados]}")   
    # Serializar el estado
    serializar_estado(departamento1, archivo_json="departamentos.json")
    # Deserializar y restaurar el estado
    nuevo_departamento1 = deserializar_estado("departamentos.json")
    print(f"\nEstado restaurado:\nEmpleados en Departamento 1: {[str(e) for e in nuevo_departamento1.empleados]}")


"""
import json

class Persona:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def __repr__(self):
        return f"Persona({self.nombre})"


class Empleado(Persona):
    def __init__(self, nombre: str, departamento=None):
        super().__init__(nombre)
        self.departamento = None
        if departamento is not None:
            self.asignar_departamento(departamento)

    def asignar_departamento(self, departamento):
        if not isinstance(departamento, Departamento):
            raise ValueError("El departamento debe ser una instancia de Departamento")
        # Eliminar de la lista del departamento anterior
        if self.departamento is not None:
            self.departamento.empleados.remove(self)
        # Asignar al nuevo departamento
        self.departamento = departamento
        departamento.empleados.append(self)

    def __repr__(self):
        dept = self.departamento.nombre if self.departamento else None
        return f"Empleado({self.nombre}, Departamento={dept})"


class Departamento:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.empleados = []

    def agregar_empleado(self, empleado: Empleado):
        if not isinstance(empleado, Empleado):
            raise ValueError("El empleado debe ser una instancia de Empleado")
        empleado.asignar_departamento(self)

    def __repr__(self):
        return f"Departamento({self.nombre})"

    # Serialización recursiva
    def to_dict(self):
        return {
            "nombre": self.nombre,
            "empleados": [{"nombre": e.nombre} for e in self.empleados]
        }

    @staticmethod
    def from_dict(data):
        depto = Departamento(data["nombre"])
        for emp_data in data.get("empleados", []):
            Empleado(emp_data["nombre"], depto)
        return depto


# Funciones de serialización y deserialización
def serializar_estado(departamento: Departamento, archivo_json="departamento.json"):
    with open(archivo_json, "w") as f:
        json.dump(departamento.to_dict(), f, indent=4)


def deserializar_estado(archivo_json="departamento.json") -> Departamento:
    with open(archivo_json, "r") as f:
        data = json.load(f)
        return Departamento.from_dict(data)


# --------------------- Ejemplo de uso ---------------------
if __name__ == "__main__":
    # Crear departamentos
    dept1 = Departamento("Desarrollo")
    dept2 = Departamento("Recursos Humanos")

    # Crear empleados
    e1 = Empleado("Juan", dept1)
    e2 = Empleado("María", dept1)
    e3 = Empleado("Carlos", dept2)
    e4 = Empleado("Ana")
    e5 = Empleado("Luis", dept2)

    # Transferencias
    e4.asignar_departamento(dept2)
    e5.asignar_departamento(dept1)

    print("Departamentos y empleados:")
    print(f"{dept1.nombre}: {[e.nombre for e in dept1.empleados]}")
    print(f"{dept2.nombre}: {[e.nombre for e in dept2.empleados]}")

    # Serializar estado
    serializar_estado(dept1, "dept1.json")

    # Deserializar estado
    nuevo_dept1 = deserializar_estado("dept1.json")
    print("\nEstado restaurado del Departamento 1:")
    print(f"{nuevo_dept1.nombre}: {[e.nombre for e in nuevo_dept1.empleados]}")

Cambios clave:

empleados ahora es propiedad de instancia (self.empleados).

Empleado.asignar_departamento elimina al empleado del departamento anterior antes de asignar el nuevo.

Serialización y deserialización incluyen la lista de empleados.

Se evita compartir listas de empleados entre diferentes instancias de departamentos. 
"""