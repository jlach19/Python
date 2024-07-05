class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def imprimir(self):
        print(f'Mi nombre es {self.nombre} y tengo {self.edad} anios de edad')

class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)
        self.grado = grado
    
    def imprimir_grado(self):
        print(f'El grado de {self.nombre} es {self.grado}')

e = Estudiante('Jose', 23, 5)
print(e.nombre)
print(e.edad)
print(e.grado)
e.imprimir()
e.imprimir_grado()
