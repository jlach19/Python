# Condicionales

my_condition = True

# Condicional if:

if  my_condition:
    print('Se ejecuta la condicion del if')

print('La ejecucion continua')

my_condition = False

if my_condition:
    print('no va ejecutar') # No se ejecutara porque es False la condicion

print('La ejecucion continua')

my_condition = 5 * 2

# Se ejecutara tambien a pesar de que no hay un valor booleano, automaticamente lo tomara como True.
if my_condition: 
    print('Se ejecuta a pesar de que sea un valor y no directamente un True pero automaticamente lo toma como verdadero')


if my_condition == 10:
    print(f'El Resultado de 5 * 2 es {my_condition}')

# Condicional else:

if my_condition > 10:
    print(f'{my_condition} Es mayor que 10')
else:
    print(f'{my_condition} Es menor igual que 10')

my_condition = 25

if my_condition > 10 and my_condition < 20:
    print(f'{my_condition} Es mayor que 10 y menor que 20')
else:
    print(f'{my_condition} Es menor igual que 10 o {my_condition} es mayor igual que 20')

my_condition = 15

if my_condition > 10 and my_condition < 20:
    print(f'{my_condition} Es mayor que 10 y menor que 20')
else:
    print(f'{my_condition} Es menor igual que 10 o {my_condition} es mayor igual que 20')

# Condicional elif:

my_condition = 1

if my_condition > 10 and my_condition < 20:
    print(f'{my_condition} Es mayor que 10 y menor que 20')
elif my_condition == 1:
    print(f'El valor es {my_condition}')
else:
    print(f'{my_condition} Es menor igual que 10 o {my_condition} es mayor igual que 20')

my_string = '' 
# Como es vacia en este caso va decir que es false
if my_string:
    print('mi cadena de texto es vacia')
elif my_string == '':
    print('mi cadena de texto coinciden')

if not my_string:
    print('mi cadena de texto es vacia')
elif my_string == '':
    print('mi cadena de texto coinciden')

# Condiciones anidadas

a = 0
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive number')
elif a == 0:
    print('A is zero')
else:
    print('A is a negative number')