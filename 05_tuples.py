# Tuplas

my_tuple = tuple() 
my_other_tuples = ()

my_tuple = (22, 1.61, 'Jose', 'Antolinez', 22)
my_other_tuples = (35, 60, 30)
otra_tupla = 'esto', 'es', 'otra', 'tupla' # Una tupla se puede crear colocando un valor y luego una coma
print(my_tuple)
print(type(my_tuple))
print(otra_tupla)

# Accediendo a elementos de la tupla:

print(my_tuple[0])
print(my_tuple[1])
print(my_tuple[2])
print(my_tuple[-1])

# Metodos de las tuplas: 

print(my_tuple.count('Jose')) # Cantidad de veces que aparece ese elemento en la tupla.
print(my_tuple.count(22))
print(my_tuple.index(22)) # Indice de la primera ocurrencia del elemento que le damos como argumento.
print(my_tuple.index('Antolinez'))

# my_tuple[1] = 2.0 es un error porque es inmutable la tupla.

# Union de tuplas:

my_sum_tuples = my_tuple + my_other_tuples
print(my_sum_tuples)

# Slicing:

print(my_sum_tuples[3:6])
print(my_sum_tuples[0:8])

# Cambiando de Tupla a Lista:

my_tuple = list(my_tuple)
print(my_tuple)
print(type(my_tuple))

# Modificando la lista creada para luego convertirla en una tupla:
my_tuple[4] = 2001
my_tuple = tuple(my_tuple)
print(my_tuple)
print(type(my_tuple))

print(len(my_tuple))

del my_sum_tuples # Elimina la tupla completamente. Pero, no se puede hacer para un elemento de la tupla.

# del my_sum_tuples[1] error
# print(my_sum_tuples) error porque ya no existe esa variable.

datos = ('Jose', 'Antolinez')
nombre, apellido = datos
for i in datos:
    print(i)