import json

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


class Empleado(Persona):
    def __init__(self, nombre, edad, id_empleado):
        super().__init__(nombre, edad)
        self.id_empleado = id_empleado
        self.departamento = None


class Departamento:
    def __init__(self, nombre):
        self.nombre = nombre
        self.empleados = []

    def agregar_empleado(self, empleado):
        if empleado.departamento is not None:
            raise ValueError("El empleado ya pertenece a un departamento")
        self.empleados.append(empleado)
        empleado.departamento = self


class Sistema:
    def __init__(self):
        self.departamentos = {}
        self.empleados = {}

    def crear_departamento(self, nombre):
        self.departamentos[nombre] = Departamento(nombre)

    def crear_empleado(self, nombre, edad, id_empleado):
        self.empleados[id_empleado] = Empleado(nombre, edad, id_empleado)

    def asignar_empleado(self, id_empleado, nombre_departamento):
        if nombre_departamento not in self.departamentos:
            raise ValueError("Departamento no existente")
        if id_empleado not in self.empleados:
            raise ValueError("Empleado no existente")

        self.departamentos[nombre_departamento].agregar_empleado(
            self.empleados[id_empleado]
        )

    def mostrar_departamentos(self):
        # Salida simple y legible del estado del sistema
        for nombre, dep in self.departamentos.items():
            print(f"Departamento: {nombre}")
            for emp in dep.empleados:
                print(f"  - {emp.nombre} (ID: {emp.id_empleado})")

    def serializar(self):
        return json.dumps({
            "departamentos": {
                nombre: [e.id_empleado for e in dep.empleados]
                for nombre, dep in self.departamentos.items()
            },
            "empleados": {
                id_e: {
                    "nombre": e.nombre,
                    "edad": e.edad
                }
                for id_e, e in self.empleados.items()
            }
        })


# Ejemplo de uso con salida sencilla
sistema = Sistema()
sistema.crear_departamento("Sistemas")
sistema.crear_departamento("Recursos Humanos")

sistema.crear_empleado("Ana", 28, 1)
sistema.crear_empleado("Luis", 35, 2)

sistema.asignar_empleado(1, "Sistemas")
sistema.asignar_empleado(2, "Recursos Humanos")

print("Estado actual del sistema:")
sistema.mostrar_departamentos()