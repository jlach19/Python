import re

my_string = "Esta es la leccion de expresiones regulares"
my_string_no = "Esta no es la leccion de expresiones regulares"

### Funcion match ###

m = re.match("Esta es la leccion",my_string) # match nos retorna una tupla con dos valores (inicio y final) de la cadena que estamos buscando dentro del string que le pasemos, en caso de que no lo encuentre nos retorna None
print(m)
print(re.match("Esta es la leccion",my_string_no))

match_no = re.match("Esta no es la leccion",my_string_no)
print(match_no)

print(re.match("expresiones regulares",my_string)) # Arroja None porque match busca es desde el principio de la cadena y lo que le pasamos esta al final
print(re.match("expresiones regulares",my_string, re.I)) # Ignora mayusculas y minusculas

result_span = m.span() #accede a span que es justo la tupla que contiene inicio y final dentro de la tupla 
print(result_span)

inicio, final = result_span
print(inicio)
print(final)
txt = my_string[inicio:final]
print(txt)
print(my_string[final]) # el indice del final esta desplazado un espacio, es decir, si llega la cadena que le pasamos hasta el indice 17 entonces nos devuelve como final el 18

if match_no is not None: 
    print(match_no)
    start, end = match_no.span()
    print(my_string_no[start:end])

### Funcion search ###
search = re.search('leccion', my_string, re.I) # es solo la primera ocurrencia
print(search)
print(search.group()) #devuelve la cadena de texto completa que coincide con la expresion regular
start, end = search.span()
print(my_string[start:end])

### Funcion findall ###
string_repeticion = 'Hola Jose, yo tambien me llamo jose'
string_findall = re.findall('jose', string_repeticion, re.I) # todas las ocurrencias
print(string_findall)

# Si no queremos usar el re.I tenemos que escribir el patron de otra forma, por ejemplo puede ser: 
string_findall = re.findall('Jose|jose', string_repeticion)
print(string_findall)

string_findall = re.findall('[Jj]ose', string_repeticion)
print(string_findall)

### Funcion split ###
# Nos busca un patron que le pasemos y apartir de ese patron nos divide la cadena y nos almacena las divisiones en una lista
string_separador = "Nombres : Jose Lesmes "
print(re.split(':', string_separador)) 

### funcion sub###
print(re.sub('expresiones regulares','RegEx', my_string)) # hace un reemplazo
print(re.sub('Jose|jose', 'JOSE', string_repeticion))
print(string_repeticion)

### Patterns###

# Para crear una variable de expresion regular usamos r'' o r""

pattern = r'[Jj]ose' # tomando en cuenta mayuscula y minuscula, cuando vemos [algo] es un conjunto 
print(re.findall(pattern, string_repeticion))

pattern = r'[Jj]ose|llamo' #igual que el anterior pero ahora le agrego otra palabra, el | significa un or 
print(re.findall(pattern, string_repeticion))

pattern = r'[0-9]' # digitos del cero al nueve
print(re.findall(pattern, string_repeticion))

string_num = "Tengo 22 anios, cumplo el 19 de abril, mido 1.62 y peso 52"
pattern = r'\d' # digitos del cero al nueve
print(re.findall(pattern, string_num))
print(re.findall(r'\d+', string_num))


pattern = r'\D' # cuando no hay digitos del cero al nueve
print(re.findall(pattern, string_num))

pattern = r'\w' # Alfanumericos (Python incluye el guian bajo como alfanumerico)
print(re.findall(pattern, string_num))

pattern = r'\W' # no alfanumericos
print(re.findall(pattern, string_num))
print(re.findall(r'\d+\W\d+|\d+', string_num))

pattern = r'\s' # espacios en blancos (espacios entre palabras, tabulaciones, saltos de linea)
print(re.findall(pattern, string_num))

pattern = r'\s' # no espacios en blanco
print(re.findall(pattern, string_num))

string_with_salto_linea = '''Mi nombre es Jose
Mi hermano es Gerardo
Estoy estudiando
'''
pattern = r'.' # los caracteres menos los salto de linea
print(re.findall(pattern, string_with_salto_linea))

regex_pattern = r'[a].' # el caracter a seguido de algun caracter que no sea el salto de linea
txt = '''Apple and banana are fruits'''
matches = re.findall(regex_pattern, txt)
print(matches)
print(re.findall(r'[0-9]+\.[0-9]+', string_num))

pattern = r'\n' # Solo los saltos de linea
print(re.findall(pattern, string_with_salto_linea))

pattern = r'\,' # cancela caracteres especiales, en este caso le indicamos la coma ( , )
print(re.findall(pattern, string_num)) # aqui en una lista metemos la cantidad de comas

pattern = r'^Mi' # principio de una linea que inicie con la cadena que le indiquemos 
print(re.findall(pattern, string_with_salto_linea))

pattern = r'^Estoy' # principio de una linea que inicie con la cadena que le indiquemos 
print(re.findall(pattern, string_with_salto_linea, re.M)) # Toma en cuenta los saltos de linea para interpretar cada nueva linea

pattern = r"Gerardo$" # final de una linea
print(re.findall(pattern, string_with_salto_linea, re.M))

# algo{n} busca n veces el valor de "algo"
pattern = r"\w{3} " # Busca exactamente 3 caracteres que no son digitos y que luego siga un espacio
print(re.findall(pattern, string_with_salto_linea))

# {n,m} busca que tenga al menos n y maximo m caracteres del valor de "algo"
pattern = r'\w{1,2}'
print(re.findall(pattern, string_with_salto_linea))

pattern = r'\d{1,2}'
print(re.findall(pattern, string_with_salto_linea))

texto = "El año es 2024 y el mes es 3."

# Buscar secuencias de uno o dos dígitos
match = re.search(r'\d{1,2}', texto)
print(match)
if match:
    print("Encontrado:", match.group())
else:
    print("No encontrado")


texto = "ababab"

# Buscar secuencias de 'ab' repetido 2 o 3 veces consecutivas
match = re.search(r'(ab){2,3}', texto) # cuando esta entre parentesis es un grupo e indica que es ese patron exactamente, en este caso es unicamente ab

if match:
    print("Encontrado:", match.group())
else:
    print("No encontrado")

other_match = re.findall(r'(ab){1,2}', texto) # esto lo que nos dice es que si encuentra una o dos veces consecutivas ab entonces devuelve en la lista ab cada vez que lo encuentre
print(other_match)

other_match = re.findall(r'[ab]{1,2}', texto) # si encuentra 1 o 2 veces consecutiva ya sea la letra a ó la letra b ó ambas

# Expresión regular con grupos
pattern = r'(\d{2})-(\d{2})-(\d{4})'
text = 'Fecha: 22-08-2023'

match = re.search(pattern, text)
if match:
    # Devuelve la coincidencia completa
    print("Coincidencia completa:", match.group())
    # Devuelve el primer grupo (día)
    print("Dia:", match.group(1))
    # Devuelve el segundo grupo (mes)
    print("Mes:", match.group(2))
    # Devuelve el tercer grupo (año)
    print("Anio:", match.group(3))

regex_pattern = r'[a].*'  #busca cualquier cadena de texto que comience con "a" seguido de cualquier número de caracteres.
txt = '''Apple and banana are fruits'''
matches = re.findall(regex_pattern, txt)
print(matches)

txt = '''I am not sure if there is a convention how to write the word e-mail.
Some people write it as email others may write it as Email or E-mail.'''
regex_pattern = r'[Ee]-?mail'  # "?" means here that '-' is optional
matches = re.findall(regex_pattern, txt)
print(matches)  

email = "joselesmes76@gmail.com"
pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-]{2,}$' # aqui el \. hace que el punto ( . ) que es un metacaracter, me lo tome como un punto literal. el {3,} significa que tenga al menos 2 caracteres
print(re.match(pattern, email))
print(re.search(pattern, email))
print(re.findall(pattern, email))