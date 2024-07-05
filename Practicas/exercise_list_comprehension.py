"""
EJERCICIO DE HACKERANK

Nos dan 3 numeros de unas coordenadas "x", "y" y "z"; tenemos que hallar todas las
permutaciones de las posibles coordenadas donde cada valor "x", "y" y "z" de va 
desde cero (0) hasta el numero de la coordenada. 

Luego debemos mostrar en pantalla todas las permutaciones tal que
la suma de "x", "y" y "z" de cada coordenada debe ser diferente a "n"
"""
if __name__ == "__main__":
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())

    k = z
    j = y
    i = x

    lista1 = [ [0, 0, k] for k in range( k + 1) ]
    
    lista2 = []
     
    for numero in range(1, j + 1):
        for sub_lista in lista1:
            lista2.append([sub_lista[0], numero, sub_lista[2]])
    
    resultado = lista1 + lista2 
    
    lista3 = []

    for numero in range(1, x + 1):
        for sub_lista in resultado:
            lista3.append([numero, sub_lista[1], sub_lista[2]])
    
    resultado += lista3

    resultado_final = [sub_lista for sub_lista in resultado if sub_lista[0] + sub_lista[1] + sub_lista[2] != n]
    print(resultado_final)
