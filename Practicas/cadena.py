'''
Definir una función que calcule la longitud de una lista o una cadena dada. (Es cierto que python tiene la función len() incorporada, pero escribirla por nosotros mismos resulta un muy buen ejercicio.
'''
def longitud_cadena(cadena):
    i = 0
    for j in cadena:
        i = i + 1
    
    return i
cadena = 'cuatro'
print(len(cadena) == longitud_cadena(cadena))
