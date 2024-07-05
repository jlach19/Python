# Operadores

print(3 + 4) # 7
print(3 - 4) # -1
print(3 * 4) # 12
print(3 % 4) # Imprime el modulo (residuo) de dividir 3 entre 4.
print(3 / 4) # 0.75
print(3 // 4) # 0, Aqui divide 3 entre 4 y el resultado lo pasa por la funcion matematica piso y ese sera nuestro resultado final.
print(2 ** 3) # 8, potencia.

print('Hola' + 'Mundo') # HolaMundo
#print('Hola ' + 5)  Error, no se puede sumar un string con un numero. 
print('Hola ' + str(5)) # Hola 5
print('Hola ' * 5) # Hola Hola Hola Hola Hola, se puede multiplicar un string con un ENTERO para asi repetir el string la cantidad de veces del entero.

my_float = 2.5 * 2
#print('Hola' * my_float) sera un error porque no se puede multiplicar un string con un float.
print('Hola ' * int(my_float))

#Operadores Comparativos

print(3 > 4)
print(3 < 4)
print(3 >= 4)
print (3 <= 4)
print(3 == 4)
print(3 != 4)

# Comparacion alfabética

print('z' > 'a')
print('z' < 'a')
print('z' >= 'a')
print ('z' <= 'a')
print('z' == 'a')
print('z' != 'a')

print('Hola' > 'Python')
print('Hola' < 'Python')
print('Hola' >= 'Python')
print ('Hola' <= 'Python')
print('Hola' == 'Hola')
print('Hola' != 'Python')


#Operadores Logicos

print(3 > 4 and 'Hola' > 'Python')
print(3 > 4 or 'Hola' > 'Python')
print(3 < 4 and 'Hola' < 'Python')
print(3 < 4 or 'Hola' > 'Python')
print(not(3 > 4))

# Operadores de Asignacion

num = 5
print(num)
num += 2
print(num)
num -= 2
print(num)
num *= 2
print(num)
num /= 2
print(num)
num = int(num)
print(num)
num %= 5
print(num)
num += 5
print(num)
num **= 3
print(num)
num //= 2
print(num)

