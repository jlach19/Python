'''
La clase ABC significa Abstract Base Class
Es la clase base en python que nos permitira convertir 
una clase en clase abstracta.

Esta clase ABC esta en el modulo abc.

abstractmethod es un decorador para definir un 
metodo abstracto
'''
from abc import ABC, abstractmethod

class Persona(ABC):
    @abstractmethod
    def __init__(self, nombre, edad, sexo, actividad):
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.actividad = actividad
    
    @abstractmethod # Esto nos obligara a que este metodo tenga que implementarse (construir su codigo) en las clases hijas. Pero, dentro de esta clase no debe contener ninguna implementacion, por eso se pone pass
    def hacer_actividad(self):
        pass

    def presentarse(self):
        print(f'Hola me llamo {self.nombre} y tengo {self.edad} años')

class Estudiante(Persona):
    def __init__(self, nombre, edad, sexo, actividad):
        super().__init__(nombre, edad, sexo, actividad)
    
    def hacer_actividad(self): #aqui tuvimos que volver a definir la funcion porque en es una metodo abstracto en la clase persona
        print(f'Estoy estudiando: {self.actividad}')

class Trabajador(Persona):
    def __init__(self, nombre, edad, sexo, actividad):
        super().__init__(nombre, edad, sexo, actividad)
    
    def hacer_actividad(self): #aqui tuvimos que volver a definir la funcion porque en es una metodo abstracto en la clase persona
        print(f'Trabajo de: {self.actividad}')

# jose = Persona('Jose', 23, 'Masculino', 'Programador')  esto nos marcara un error porque esta es una clase abstracta y no se puede instanciar.

# Observemos que tanto la clase de Estudiante como de Trabajador tienen el metodo de hacer_actividad pero la implementacion de ambos es diferente
jose = Estudiante('Jose', 23, 'Masculino', 'Programacion')
gerardo = Trabajador('Gerardo', 23, 'Masculino', 'Arquitecto')

jose.presentarse()
jose.hacer_actividad()
print()
gerardo.presentarse()
gerardo.hacer_actividad()
