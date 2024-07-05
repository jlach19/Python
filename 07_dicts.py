# Diccionarios

# Creando diccionarios:

my_dict = dict()
my_other_dict = {}

print(type(my_dict))
print(type(my_other_dict))

my_other_dict = {"Nombre": 'Jose', 'Apellido': 'Antolinez', 'Edad': 22, 1: 'Python'}

my_dict = {
        "Nombre": 'Jose',
        'Apellido': 'Antolinez',
        'Edad': 22,
        'Lenguajes': {'Python', 'Swift', 'Kotlin'},
        1: 1.61
    }

#Las tuplas pueden ser claves de los diccionarios
diccionario = {('nombre', 'apellido'): 'Jose'}
# las listas no pueden ser claves en los diccionarios pero los conjuntos si con la funcion frozenset
diccionario_1 = {frozenset(['nombre', 'apellido']): 'Lesmes'}

print(my_dict) 
print(my_other_dict)

print(len(my_other_dict)) # Indica el numero de pares de clave:valor in el diccionario. Output: 4
print(len(my_dict))

print('\n')

# Accediendo a elementos de los diccionarios:

print(my_dict['Nombre']) # Output: Jose
my_dict['Nombre'] = 'Lesmes' # Cambia el valor de la clave Nombre del dict
print(my_dict['Nombre']) # Output: Lesmes
print(my_dict) # Output: {'Nombre': 'Lesmes', 'Apellido': 'Antolinez', 'Edad': 22, 'Lenguajes': {'Kotlin', 'Swift', 'Python'}, 1: 1.61}
print(my_dict.get('Edad')) # Output: 22
print(my_dict.get('country')) # Output: None

print('\n')

# Añadiendo elementos al diccionario:

my_dict['calle'] = 'Tazon'
print(my_dict)

print('\n')

# Eliminando elementos del diccionario:

del my_dict['calle'] # Elimina este elemento del diccionario (que es un par con la relacion clave:valor)
print(my_dict)
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
valor_pop = dct.pop('key1') # Elimina el elemento cuya clave es key1. Retorna el valor de esa clave, sin embargo, puede ser usado sin retorno para que simplemente haga la eliminacion y ya
print(valor_pop)
print(dct)
dct.popitem() # Elimina el ultimo elemento
print(dct)


print('\n')

# Verificando si un elemento esta en el diccionario
print('Nombre' in my_dict) # aqui tenemos que ver si la clave esta en el diccionario
print('Antolinez' in my_dict)

print('\n')

# Algunos metodos que podemos usar en los diccionarios:

print(my_dict.items()) # nos regresa el listado de los elementos en forma de pares. En cada par los elementos son (key, valor). Esto por ejemplo nos ayuda a poder iterar dentro del diccionario para que nos devuelva en cada iteracion el el key y el valor.
for key, value in my_dict.items():
    print(f'{key}: {value}')

print(my_dict.keys()) # Nos retorna el listado de los keys (claves).
print(my_dict.values()) # Nos retorna el listado de los valores. 

my_new_dict  = dict.fromkeys(my_dict) # Crea un diccionario nuevo con las keys pero sin valores.
print(my_new_dict)

my_list = ['Nombre', 1, 'Piso']
my_new_dict = dict.fromkeys(my_list)  
print(my_new_dict)

my_new_dict  = dict.fromkeys(('Nombre', 1, 'Piso'))
print(my_new_dict)


my_new_dict  = dict.fromkeys(my_dict, ('Jose', 'Antolinez')) # Cuando tiene dos argumentos lo que hace es que el primer argumento se refiere a las claves que va tener (en este caso toma son las claves del diccionario que pasamos como argumento) y el segundo argumento es el valor que van a tener todas las claves en este nuevo diccionario.
print(my_new_dict)

print('\n')

# Conversion de diccionario a otra estructura de datos.
# Solo nos regresara los keys en las respectivas estructuras.
print(list(my_new_dict.values()))
print(dict.fromkeys(list(my_new_dict.values())))
print(tuple(my_new_dict))
print(set(my_new_dict))
print(type(my_new_dict.values()))# el tipo de dato es un: diccionario de valores

#Eliminando el diccionario completamente
del my_new_dict

# Copiando un diccionario:

dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct_copy = dct.copy() # {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}

# Limpiando un diccionario:

dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.clear()) # None