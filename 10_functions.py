# Funciones

def my_function():
    print('Esto es una funcion')

my_function()

# Funciones con argumentos:

def sum_two_values(first_number, second_number):
    print(first_number + second_number)

sum_two_values(5, 7)
sum_two_values('5', '7') # Output: 57 ya que la suma de dos strings es su concatenacion

# Funciones con retorno.

def sum_two_values_with_return(first_value, second_value):
    return first_value + second_value # Los retornos deben ser almacenados en alguna variables.

my_result = sum_two_values_with_return(10, 5)
print(my_result)

def buscar(lista, elemento):
   for i in range(len(lista)):
       if lista[i] == elemento:
           return i
   return None

posicion = buscar([1, 2, 3, 4, 5], 3)
if posicion is None:
   print("Elemento no encontrado")
else:
   print(f"Elemento encontrado en la posición {posicion}")

# Podemos guardar el resultado de una funcion que no retorna nada (None) en variables

my_result = sum_two_values(10,5)
print(my_result)

def print_name(name, surname):
    print(f'{name} {surname}')

print_name('Antolinez', 'Jose')
print_name(surname='Antolinez', name='Jose') # Aqui no importa el orden ya que estan pasandose los argumentos con la nomenclatura de clave-valor.

# Parametros con valor por defecto.

def print_name_with_default(name, surname, alias = 'Sin alias'):
    print(f'{name} {surname} {alias}')

print_name_with_default('Jose', 'Antolinez', 'JLes')
print_name_with_default('Jose', 'Antolinez') # Podemos ver que como no le pasamos ningun argumento al parametro alias, tomo el valor por defecto que se definio en la funcion.

# Funciones con numeros arbitrarios de argumentos.

def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num
    return total
print(sum_all_nums(2, 3, 5)) 

def suma(*numeros):
    print(*numeros) # Aqui imprime solo cada uno de los argumentos que se pasen en la funcion
    print(numeros) # El asterisco en '*numeros' solo nos dice que no sabemos cuantos parametros son y que una vez sean pasados a la funcion me los incluya a cada uno dentro de una tupla en el parametro numeros.
    return sum(numeros) # esta funcion utiliza como argumento un iterable(listas, tuplas, diccionarios y conjuntos) y sus elementos deben ser numeros. Los que hace es sumar todos los elementos del iterable. Puede recibir un segundo argumento que seria el numero inicial para comenzar a sumar (por defecto es el cero)

resultado = suma(3,4,5,6)
print(resultado)

def print_upper_texts(*texts):
    for text in texts:
        print(text.upper())

print_upper_texts('Hola', 'Python', 'Jose')

numbers = range(2, 7)  # normal call with separate arguments
print(list(numbers)) # Output: [2, 3, 4, 5, 6]
args = [2, 7]
numbers = range(*args)  # call with arguments unpacked from a list
print(numbers)      # Output: [2, 3, 4, 5,6]

countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
fin, sw, nor, *rest = countries
print(fin, sw, nor, rest)   # Output: Finland Sweden Norway ['Denmark', 'Iceland']
numbers = [1, 2, 3, 4, 5, 6, 7]
one, *middle, last = numbers
print(one, middle, last)      #  Output: 1 [2, 3, 4, 5, 6] 7

def unpacking_person_info(name, country, city, age):
    return f'{name} lives in {country}, {city}. He is {age} year old.'
dct = {'name':'Asabeneh', 'country':'Finland', 'city':'Helsinki', 'age':250}
print(unpacking_person_info(**dct)) # Output: Asabeneh lives in Finland, Helsinki. He is 250 years old.

def packing_person_info(**kwargs): # kwargs es en referencia a keyword arguments (pero puede ser cualquier nombre), se usa para elementos que seran de forma clave valor
    # check the type of kwargs and it is a dict type
    print(type(kwargs))
    print(kwargs)
    # Printing dictionary items
    for key in kwargs:
        print(f"{key} : {kwargs[key]}")
    return kwargs

print(packing_person_info(name="Asabeneh", country="Finland", city="Helsinki", age=250))

# Sprending
lst_one = [1, 2, 3]
lst_two = [4, 5, 6, 7]
lst = [0, *lst_one, *lst_two]
print(lst)          # Output: [0, 1, 2, 3, 4, 5, 6, 7]
country_lst_one = ['Finland', 'Sweden', 'Norway']
country_lst_two = ['Denmark', 'Iceland']
nordic_countries = [*country_lst_one, *country_lst_two]
print(nordic_countries)  # ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']

#Funcion Enumerate
frutas = ['manzana', 'banana', 'cereza']
for indice, fruta in enumerate(frutas):
   print(f"Índice: {indice}, Fruta: {fruta}")

# Funciones Recursivas
def factorial(numero):
    if numero == 1:
        return 1
    else:
        return numero * factorial(numero - 1)
    
print(factorial(5)) # Output: 120

def impresion_recursiva_descendente(number):
    if number == 1:
        print(number)
    elif number < 0:
        return        
    else:
        print(number)
        impresion_recursiva_descendente(number - 1)

impresion_recursiva_descendente(5)