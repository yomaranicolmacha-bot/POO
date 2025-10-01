class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def presentarse(self):
        return f"hola, soy {self.nombre} y tengo {self.edad} años"

class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):

        super().__init__(nombre, edad)
        self.carrera = carrera
    
    def presntarse(self):

         return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

persona1 = Persona("Maria", 23)
estudiante1 = Estudiante("David", 18, "Ingeniería Industrial")

print(persona1.presentarse())
print(estudiante1.presentarse())
