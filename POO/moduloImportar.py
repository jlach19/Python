# Este es la copia del archivo donde se explica property pero lo usaremos ahora como un modulo que sera importado en el fichero 06_modules_classes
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
    
    def __del__(self):
        print(f'Persona: {self.__nombre}')


'''
El siguiente condicional lo que hara es que
si este codigo se esta ejecutando en este archivo
entonces hace lo que este dentro del bloque del if.

Esto permite que si se esta importando entonces en otro archivo
me va a decir que __name__ sera el nombre de este modulo porque
sera el codigo que se importo, es decir, se considerara en ese archivo
como un modulo secundario y, por lo tanto, __name__ sera distinto de __main__

De esta forma, en el archivo donde se importo no se tomara en cuenta
el bloque de codigo que esta dentro del if
'''
if __name__ == '__main__':
    jose = Persona('Jose')
    nombre = jose.nombre
    print(nombre)

    jose.nombre = 'Lesmes' 
    nombre = jose.nombre
    print(nombre)
