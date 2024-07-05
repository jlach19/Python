 # Bucles o ciclos

# While

my_condition = 0

while my_condition < 10:
    print(my_condition)
    my_condition += 2

# se puede añadir un else al while, es opcional

while my_condition < 10:
    print(my_condition)
    my_condition += 1
else:
    print('Mi condicion es mayor o igual que 10')

print('La ejecucion continua')

while my_condition < 20:
    my_condition += 1
    if my_condition == 15:
        print('Se detiene la ejecucion')
        break # sale del bucle while
    print(my_condition)

count = 0

while count < 5:
    if count == 3:
        count = count + 1
        continue
    print(count)
    count = count + 1

# Bucle For

my_list = [35 , 24 , 62, 52, 30, 30 , 17]

for element in my_list:
    print(element)

print('\n')

my_tuple = (22, 1.61, 'Jose', 'Antolinez', 22)

for element in my_tuple:
    print(element)

print('\n')

my_set = {"Jose", 'Antolinez', 22 }

for element in my_set:
    print(element)

print('\n')

my_dict = {"Nombre": 'Jose', 'Apellido': 'Antolinez', 'Edad': 22, 1: 'Python'}

for element in my_dict:
    print(element)

print('\n')

for key, value in my_dict.items():
    print(key, value)

print('\n')

# Se puede usar un else dentro del for
for element in my_dict.values():
    print(element)
else:
    print('El bucle for ha finalizado')
print('\n')

for element in my_dict:
    print(element)
    if element == 1:
        break
    print('Se ejecuta')
else:
    print('El bucle for ha finalizado')

print('\n')

for element in my_dict:
    print(element)
    if element == 'Edad':
        continue # Lo que hace es que rompe solo esta iteracion, es decir, que deja de ejecutar y pasa al siguiente elemento de la iteracion y repite el codigo. Tambien se usa en el while
    print('Se ejecuta')
else:
    print('El bucle for ha finalizado')

print('\n')

language = 'Python'

for letter in language:
    print(letter)

# Funcion Rango

lst = list(range(11)) 
print(lst) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
st = set(range(1, 11))    # 2 arguments indicate start and end of the sequence, step set to default 1
print(st) # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

lst = list(range(0,11,2))
print(lst) # [0, 2, 4, 6, 8, 10]
st = set(range(0,11,2))
print(st) #  {0, 2, 4, 6, 8, 10}

for i in range(len(language)):
    print(language[i])

# Funcion integrada enumarate en un for

for index, item in enumerate([20, 30, 40]):
    print(index, item)


fruits = ['banana', 'orange', 'mango', 'lemon', 'lime']                    
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']
fruits_and_veges = []
for f, v in zip(fruits, vegetables):
    fruits_and_veges.append({'fruit':f, 'veg':v})

print(fruits_and_veges)
