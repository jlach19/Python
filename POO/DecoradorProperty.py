class Persona:
    def __init__(self, nombre):
        self.__nombre = nombre
    
    @property
    def nombre(self):
        return self.__nombre
    
    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @nombre.deleter
    def nombre(self):
        del self.__nombre

jose = Persona('Jose')
nombre = jose.nombre
print(nombre)

#jose.nombre = 'Lesmes' # No me dejara modificarlo porque es un getter (hasta este punto no habiamos puesto el @nombre.setter)

jose.nombre = 'Lesmes' # Aqui si se pudo modificar porque agregamos @nombre.setter
nombre = jose.nombre
print(nombre)


""" 
ESTE CODIGO NOS ARROJARA UN ERROR PORQUE HACE QUE SE BORRE EL ATRIBUTO Y AL IMPRIMIRLO OBVIAMENTE NO LO ENCONTRARA
el "del" funcionara porque existe el @nombre.deleter, si no entonces no funciona

del jose.nombre

nombre = jose.nombre
print(nombre)
"""

