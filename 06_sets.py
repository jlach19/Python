# Sets

my_set = set()
my_other_set = {"Jose", 'Antolinez', 22 }

print(type(my_set))
print(type(my_other_set))
print(len(my_other_set))

print('\n')

# Añadiendo elementos al conjunto: 

my_other_set.add("Lesmes")
print(my_other_set) # No es ordenado.

my_other_set.add("Lesmes")
print(my_other_set) # no admite repeticion.

my_other_set.update([2001, 'april']) # Toma como argumentos a una lista y esos elementos se lo añade al conjunto al cual se le esta aplicando el metodo.

print('\n')

# Checking de un elemento en un conjunto:

print('Jose' in my_other_set)
print('JoseL' in my_other_set)

print('\n')

# Eliminando elementos de un conjunto:

my_other_set.remove('Lesmes')
print(my_other_set)

print('\n')

# Limpiando un conjunto:

my_other_set.clear()
print(len(my_other_set))

print('\n')

# Eliminando un conjunto:

del my_other_set
# print(my_other_set) NameError name 'my_other_set' is not defined

print('\n')

# Cambiando de un conjunto a una lista:

my_set = {'Jose', 'Antolinez', 22}
my_list = list(my_set)
print(my_list) 


print('\n')

# Union de conjuntos:

my_other_set = {'Kotlin', 'Swift', 'Python'}

my_new_set = my_set.union(my_other_set)
print(my_new_set)

my_other_set.update(my_set) # toma como argumento un conjunto y todos sus elementos los incluye en el conjunto al cual se le esta aplicando el metodo.
print(my_other_set)

unions_sets = my_new_set.union(my_new_set).union(my_set).union({'JavaScript', 'C#'})
print(unions_sets)

print('\n')

# Diferencia de conjuntos:

diferencia = my_new_set.difference(my_set) # Agarra los elementos del conjunto que se encuentra como argumentos y se los elimina al conjunto al cual se le esta aplicando el metodo.
print(diferencia)

print('\n')

# Interseccion de conjunto:

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item3', 'item2'}
print(st1.intersection(st2)) # Output: {'item3', 'item2'}

print('\n')

# Subconjunto y super conjuntos:

A = {1, 2, 3, 4, 5}
B = {1, 2, 3}
print('El conjunto A es superconjunto de B? : ', A.issuperset(B))  # Aqui el super conjunto es A y esta verificando si A es super conjunto del conjunto B. Output : True
print('El conjunto A es superconjunto de B? : ', A > B) # Es igual que decir que A es superconjunto de B
print('El conjunto B es subconjunto de A? : ',B.issubset(A))  # B es subconjunto de A. Output: True
print('El conjunto b es subconjunto de A? : ', B <= A) # Es igual que decir que A es superconjunto de B

print('\n')

# Diferecnia simetrica:

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
print(st2.symmetric_difference(st1)) # Output: {'item1', 'item4'}



