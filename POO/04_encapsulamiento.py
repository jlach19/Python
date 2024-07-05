class MiClase:
    def __init__(self):
        self._atributo_privado = 'Valor 1'
        self.__atributo_muy_privado = 'Valor 2'
    
    def __hablar():
        print('Hola ¿como estas?')

class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad
    
    def get_nombre(self):
        return self._nombre
    
    def set_nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre
    
objeto = MiClase()
print(objeto._atributo_privado)

# print(objeto.__atributo_muy_privado) # No podremos acceder porque es muy privado
# objeto.__hablar() # no podremos acceder porque es privado

# GETTERS Y SETTERS
jose = Persona('Jose', 23)
nombre = jose.get_nombre()
print(nombre)

jose.set_nombre('Lesmes')
nombre = jose.get_nombre()
print(nombre)

# Observemos que se pueden modificar los atributos privados
gerardo = Persona('Gerardo', 23)
gerardo._nombre = 'Enrique'
print(gerardo._nombre)