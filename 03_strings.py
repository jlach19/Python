# Strings

my_string = 'String'
print(my_string)
print(len(my_string)) # impresion de longitud de la variable

# Secuencias de Escape en Strings

my_new_line_string = "Aqui abra un salto de linea\nahora veremos que pasamos a una nueva linea"
print(my_new_line_string) #Impresion con salto de linea

my_tab_string = '\tEste es un string con tabulacion' 
print(my_tab_string) #añade una tabulacion de ocho espacios

my_backslash_string = 'Esto es un backslash (\\)'
print(my_backslash_string) # To write a backslash

# Formateo

name, second_name, age, tamano = 'Jose', 'Lesmes', 22, 1.61
print('Mi nombre es %s %s, mi edad es %d y mido %f lo que es redondeado a %.1f' %(name, second_name, age, tamano, tamano)) # Con el operador %
print('Mi nombre es {} {} y mi edad es {}'.format(name, second_name, age)) # Con str.format
print(f'Mi nombre es {name} {second_name}, mi edad es {age} y mido {tamano:.1f}') # Interpolacion

# Desempaquetado de Caracteres
language = 'Python'
a,b,c,d,e,f = language #La cantidad de varaibles debe ser la misma cantidad de caracteres que hay en el string almacenado en la variable language
print(a) # Output: P
print(b) # Output: y
print(c) # Output: t
print(d) # Output: h
print(e) # Output: o
print(f) # Output: n

# Accediendo a caracteres de un String por su indice

first_letter = language[0]
print(first_letter) # Output: P
second_letter = language[1]
print(second_letter) # Output: y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter) # Output: n
last_letter = language[-1]
print(last_letter) # Output: n
second_last = language[-2]
print(second_last) # Output: o

# Division

language_slice = language[1:3] #comienza con el indice 1 (inclusivo) y termina hasta el indice 3 (exclusivo)
print(language_slice) # Output : yt

language_slice = language[1:] #comienza con el indice 1 (inclusivo) y termina hasta el final del string almacenado el language
print(language_slice) # Output: ython

language_slice = language[:3] # Comienza desde el primer indice de la cadena hasta el indice 3 (exclusivo).
print(language_slice) # Output: Pyt

language_slice = language[:] # Copia la cadena de caracteres
print(language_slice) # Output: Python

last_three = language[-3:]
print(last_three)   # Output: hon

# Parametro Paso

language_slice = language[1:6:2]
print(language_slice)

language_slice = language[1::2] # Es igual que el anterior.
print(language_slice)

frase = '¡Hola, Mundo!'
print(frase[7:12:2])

language_slice = language[0:6:2] 
print(language_slice) # Output: Pto

# Reverse

reversed_language = language[::-1]
print(reversed_language)

reversed_language = language[::-2]
print(reversed_language) # Output: nohtyP

# Metodos para strings
language = 'python'
print(language.capitalize()) # Convierte la primera letra del String en Mayuscula
print(language.upper()) # Convierte el String en mayuscula sostenida.
print(language.count('t')) # Devuelve la cantidad de veces que se repite el caracter que le pase de argumento. 
print(language.isnumeric()) # devuelve un booleano dependiendo si es numerico language o no.
print('1'.isnumeric())
print(language.lower()) # Convierte todo en minuscula.
print(language.upper().isupper()) # Retorna un booleano. Primero convierte en mayuscula sostenida y luego devuelve True ya que esta verificando que language es mayuscula sostenida con el isupper, lo cual es cierto.
print(language.lower().isupper())
print(language.startswith('py')) # Retorna booleano. verifica si el string comienza con el argumento que le pasemos al metodo. En este caso es True.
print(language.endswith("n")) # Verifica si el String finaliza con el argumento que le inidcamos, retornando un booleano

challenge = 'thirty days of python' 
print(challenge.find('y'))  # Retorna el indice de la primera ocurrencia de un substring, si no encuentra entonces Retorna -1. Output: 5
print(challenge.find('th')) # Output: 0
print(challenge.rfind('y'))  # Retorna el indice de la ultima ocurrencia de un substring, si no encuentra entonces Retorna -1 . Output: 16
print(challenge.rfind('th')) # Output: 17
print(challenge.index('da')) # Retorna el indice de la primera aparicion del substring que le pasamos como argumento. Output: 7
print("Hola mundo mundo".index('mundo', 6)) # El primer argumento se refiere al substring que queremos buscar y el segundo argumento es a partir de qué indice (inclusivo) del String principal vamos a comenzar a buscar. Output : 11
print("Hola mundo mundo".index('mundo', 6, 16)) # El tercer argumento se refiere al indice (exclusivo) del final de de la busqueda que vamos hacer pa ra hallar el substring.Output : 11
print(challenge.rindex('day')) # Retorna el indice de la ultima aparicion del substring que le pasamos como argumento. Output: 7

'''
La diferencia entre find() e index() es que cuando cuando no encuentra el substring find() retorna -1 y el otro retorna un ValueError
'''
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ' '.join(web_tech) # Retorna una concatenacion
print(result) # Output: HTML CSS JavaScript React

challenge = 'thirty days of python'
print(challenge.swapcase())   # Convierte todas las minusculas en mayusculas y viceversa. Output: THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # Output: tHIRTY dAYS oF pYTHON


