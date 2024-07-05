# EJERCICIO
class Estudiante:
    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
    
    def estudiar(self):
        print(f'El estudiante {self.nombre} esta estudiando')

name = input('Dime el nombre del estudiante: ')
edad = input('Dime la edad del estudiante: ')
grado = input('Dime el grado del estudiante: ')

primer_estudiante = Estudiante(name, edad, grado)

estudiar = input(f'''
Si quiere estudiar escribe "estudiar"
si no presione ENTER
''')

if estudiar.lower() == "estudiar":
    primer_estudiante.estudiar()