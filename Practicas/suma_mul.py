'''
Escribir una función sum() y una función multip() que sumen y multipliquen respectivamente todos los números de una lista. Por ejemplo: sum([1,2,3,4]) debería devolver 10 y multip([1,2,3,4]) debería devolver 24.
'''
def suma(list):
    i = 0
    for j in list:
        i = i + j
    return i

def multiplicacion(list):
    i = list[0]
    for j in list[1:]:
        i = i * j
    return i 

lista = [1,2,3,4]
print(suma(lista))
print(multiplicacion(lista))