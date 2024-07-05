# Aqui el 5 es una variable global y la funcion no modificara a la variable x fuera de ella
x = 5

def add():
    x = 3
    x = x + 5
    print(x)

add()
print(x)

# Aqui la variable x de afuera si sera modificada por la funcion
x = 5

def add():
    global x
    x = 3
    x = x + 5
    print(x)

add()
print(x)
