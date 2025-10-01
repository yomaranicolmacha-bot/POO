class Alumno:
    def __init__(self, nombre, apellido, edad, genero):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.genero = genero
    
    def __str__(self):
        return f"""CLASE: ALUMNO
Atributos:
Nombre = {self.nombre}
Apellido = {self.apellido}
Edad = {self.edad}
Genero = {self.genero}
"""
    
Desaprobado1 = Alumno("Carlos", "Ramos", 40, "Masculino")
print(Desaprobado1)