#Código genera por el modelo MISTRAL:7B
import json
from typing import List, Dict, Any

class Persona:
    def __init__(self, nombre: str, apellido: str):
        self.nombre = nombre
        self.apellido = apellido

class Empleado(Persona):
    def __init__(self, nombre: str, apellido: str, sueldo: float):
        super().__init__(nombre, apellido)
        self.sueldo = sueldo

class Departamento:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.empleados = []

    def agregar_empleado(self, empleado: Empleado) -> None:
        if not isinstance(empleado, Empleado):
            raise ValueError("El objeto dado no es un empleado válido")
        if any([dep.nombre == self.nombre for dep in empleado.departamentos]):
            raise ValueError("El empleado ya está asignado a otro departamento")
        empleado.departamentos.append(self)
        self.empleados.append(empleado)

    def consultar_empleados(self) -> List[Empleado]:
        return self.empleados

    def transferir_empleado(self, empleado: Empleado, nuevo_departamento) -> None:
        if not isinstance(nuevo_departamento, Departamento):
            raise ValueError("El objeto dado no es un departamento válido")
        if any([dep.nombre == nuevo_departamento.nombre for dep in empleado.departamentos]):
            raise ValueError("El nuevo departamento ya tiene al menos un empleado asignado")
        index = self.empleados.index(empleado)
        empleado.agregar_departamento(nuevo_departamento)
        nuevo_departamento.agregar_empleado(empleado)
        self.empleados.pop(index)

    def __repr__(self):
        return f"Departamento({self.nombre}, {len(self.empleados)} empleados)"

# Atributo de clase compartido
Empleado.departamentos = []

def serializar_estado(objeto: Any) -> str:
    return json.dumps(objeto, default=lambda o: o.__dict__)

def deserializar_estado(json_string: str) -> Any:
    return json.loads(json_string, object_hook=lambda d: _deserializar_objeto(d))

def _deserializar_objeto(data: Dict[str, Any]) -> Any:
    if '__class__' in data and data['__class__'] == 'Departamento':
        return Departamento(**data)
    elif '__class__' in data and data['__class__'] == 'Empleado':
        empleado = Empleado(**data)
        empleado.departamentos = [d for d in data['departamentos'] if isinstance(d, dict)]
        return empleado
    else:
        return data

# ===============================
# Variabales añadidas para la prueba de la función
# ===============================
if __name__ == "__main__":
    emp1 = Empleado("Juan", "Pérez", 1200)
    dep1 = Departamento("Sistemas")

    print("Empleado:", emp1.nombre, emp1.apellido, emp1.sueldo)
    print("Departamento:", dep1)

    try:
        dep1.agregar_empleado(emp1)
        print("Empleado agregado al departamento")
    except Exception as e:
        print("Error:", e)

    print("Empleados en Sistemas:", dep1.consultar_empleados())





