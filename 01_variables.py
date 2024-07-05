#Variables.

my_string_variable = 'My String variable'
my_int_variable = 5
my_bool_variable = True

# Concatenacion de variables en un print.
print(my_string_variable, my_int_variable, my_bool_variable) #cada argumneto lo convierte en un string y lo imprime.

# Conversion de una variable a otro tipo de dato.
my_int_to_string_variable = str(my_int_variable)
print(my_int_to_string_variable)
print(type(my_int_to_string_variable))

# Algunas Funciones del sistema.
print(len(my_string_variable)) #Imprime el numero de caracteres, incluyendo los espacios.

first_name = input('What is your name? ') # Imprime por consola el string que le indicamos y lo que nosotros escribamos en la consola se guarda en la variable first_name.
age = input('How old are you? ') # Imprime por consola el string que le indicamos y lo que nosotros escribamos en la consola se guarda en la variable age.

print(first_name)
print(age)

# Declaracion de variables en una sola linea
name, surname, age = 'Jose', 'Antolinez', 22
print('Me llamo', name, surname, 'Mi edad es', age)

# Podemos asignarle None a una variable para resetarla

name = None
print(name)

datos = ('Jose', 'Antolinez')
datos_1 = ['Jose', 'Antolinez'] 

nombre, apellido = datos
nombre_1, apellido_1 = datos_1

