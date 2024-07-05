# Listas

# Formas para crear listas
my_list = list() # 1era Forma
my_other_list = [] # 2da Forma

print(len(my_list)) # Output: 0

my_list = [35 , 24 , 62, 52, 30, 30 , 17]
print(my_list) # Output: [35 , 24 , 62, 52, 30, 30 , 17]
print(len(my_list)) # Output : 7

my_other_list = ['Jose', 22, 1.61]
print(my_other_list)

print(type(my_other_list))
print(type(my_list))

#Accediendo a los valores de una lista

print(my_other_list[0])
print(my_other_list[1])
print(my_other_list[-1])
# print(my_other_list[3]) IndexError
# print(my_other_list[-4]) IndexError

print(my_other_list.count("Jose"))
print(my_list.count(30)) # Retorna el numero de ocurrencia de un valor, en este caso de 30.

print(my_list.index(24))    

# Desempaquetado de una Lista

# 1era Forma
age, height, name = my_other_list[1], my_other_list[-1], my_other_list[0]
print(name)
print(age)
print(height)

# 2da Forma (Recomendada)
name, age, height = my_other_list
print(name)
print(age)
print(height)

fruits = ['banana', 'orange', 'mango', 'lemon','lime','apple']
first_fruit, second_fruit, third_fruit, *rest = fruits # Usamos *rest para añadir los demas elementos de la lista a otra sublista.
print(first_fruit)     # Output: banana
print(second_fruit)    # Output: orange
print(third_fruit)     # Output: mango
print(rest)           # Output: ['lemon','lime','apple']

first, second, third,*rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(first)          # Output: 1
print(second)         # Output: 2
print(third)          # Output: 3
print(rest)           # Output: [4,5,6,7,8,9]
print(tenth)          # Output: 10

# Slicing de las Listas

fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4] # Quiere decir que va desde la posicion cero hasta la 3
print(all_fruits) # Output: ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:] 
print(all_fruits) # Output: ['banana', 'orange', 'mango', 'lemon']
orange_and_mango = fruits[1:3] 
print(orange_and_mango) # Output: ['orange', 'mango']
orange_mango_lemon = fruits[1:]
print(orange_mango_lemon) # Output: ['orange', 'mango', 'lemon']
banana_and_mango= fruits[::2] 
print(banana_and_mango) # Output: ['banana', 'mango']

# Concatenacion de Listas

suma_listas = my_other_list + my_list
print(suma_listas)
print(len(suma_listas))

# Modificaciones a la Lista
fruits[len(fruits) - 1] = "apple" # Edita el valor del elemento en el indice especificado en esa lista.
print(fruits)

fruits = ['banana', 'orange', 'mango', 'lemon']
does_exist = 'banana' in fruits # el operador "in" nos retorna un booleano y nos permite ver si un elemento esta o no en alguna colleccion.
print(does_exist)  # Output: True
does_exist = 'lime' in fruits
print(does_exist)  # Output: False

newlist = [x if x != "banana" else "orange" for x in fruits] # Te agrega a new_list el elemento de la lista en caso de que no sea banana pero en caso de que sea banana entonces te retorna orange en la lista
print(newlist) # Output: ['orange', 'orange', 'mango', 'lemon']

my_other_list.append(2001) # Añade este elemento a la lista a la derecha de ella.
print(my_other_list)

my_other_list.insert(1, 'Lesmes') # Inserta el elemento en la lista en el indice que le indicamos y luego corre lo demas a la derecha.
print(my_other_list)

my_other_list.remove(2001) # Elimina la primera ocurrencia de ese elemento en la lista.
print(my_other_list)

my_list.remove(30)

print(my_list)

removed_item = my_list.pop() # El metodo pop nos elimina el ultimo elemento de la lista pero tambien podemos darle como argumento el indice que queremos eliminar. Sin embargo, el pop por si solo nos retorna ese elemento que elimino de la lista , y la lista a su vez fue modificada.
print(removed_item)
print(my_list)
print(my_list.pop(2))
print(my_list)

del my_list[2] # Elimina el elemento de la lista pero no lo alamcena
print(my_list)
list_cities = ['Caracas', 'San Cristobal', 'Barinas']
del list_cities # Elimina la Lista completamente.
#print(list_cities) NameError, elimino la lista por completo y por lo tanto ya no esta definida.

fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[1:3] # Output: ['orange', 'mango']
print(fruits) # Output: ['orange', 'lime']

my_new_list = my_list.copy() # Copia la Lista
my_list.clear() # Vacia la lista.
print(my_list) # Output: []
print(my_new_list)

my_new_list.reverse() # Ordena la Lista en reversa
print(my_new_list)

my_new_list.sort() # ordena de forma ascendente si la lista contiene numero, pero si contine caracteres o strings lo ordena de forma alfabetica
print(my_new_list)

my_new_list.extend(['esto', 'es', 'una', 'lista']) # extiende la lista recibiendo como argumentos una lista para agregarla.
print(my_new_list)







