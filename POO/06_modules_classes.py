# Aqui lo que haremos es importar de un modulo alguna clase.
# Tenemos un modulo con la clase Persona, entonces lo que haremos sera:

from moduloImportar import Persona

print(__name__)
print('Creacion objetos'.center(30, '-')) # Creamos una linea que contenga 30 caracteres de los cuales el string va estar centrado y los espacios hacia la derecha y las izquieda los llenaremos de -
gerardo = Persona('Gerardo')
print(gerardo.nombre)

print('Eliminacion objetos'.center(30, '-'))
del gerardo