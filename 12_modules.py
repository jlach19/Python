### MODULOS

import mymodule # Aqui debemos acceder exactamente al fichero donde esta el codigo que deseamos reutilizar o importar.

from mymodule import print_value # Importa un codigo en concreto de este fichero. si quiero ver que sean varias puedo separar cada funcion por comas. por ejemplo: print_value, sum

mymodule.sum(5,3,1)
mymodule.print_value('hola')

# Podemos integrar modulos que estan ya definidas por python.

import math # es un modulo que permiten hacer operaciones matematicas. Cuando hacemos esto entonces al usar alguna funcion de este modulo debemos usar la nomenclatura modulo.funcion

print(math.pi) 

from math import* # Importa toda el modulo de math y asi podemos llamar a la funcion de math simplemente escribiendo la funcionn sin estar antecedido por el nombre del modulo.

print(sin(0))

from math import pi as pi_value # aqui lo identificamos con otro nombre.

print(pi_value)

from mymodule import sum as suma, print_value as impresion
suma(5,3,1)
impresion('Hola')

#help(math) # muestra la documentacion del objeto que se pase como argumento
#print(dir(list())) # Aqui me imprime una lista pro consola donde sus elementos son todos los atributos y metodos que se pueden aplicar al objeto lista

# Accedemos al nombre de este modulo
print(__name__)

import marshal as algo

# accedemos al nombre del modulo llamado
print(algo.__name__) 

### ENRUTAMIENTO DE MODULOS 

# Entrar a la carpeta llamada "enrutamiento" y acceder al modulo que esta ahi

from enrutamiento.module_other import saludar as saludo

saludo('Jose')

# Acceder a un modulo que esta en la carpeta anterior podemos verlo como se hace en el archivo que esta dentro de la carpeta "enrutamiento"