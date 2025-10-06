def decorador(funcion_a_decorar):
    def funcion_decorada():
        print('Antes de ejecutar la funcion')
        funcion_a_decorar() # Aqui ejecuto la funcion pasada como argumento tal y como estaba originalmente
        print('Despues de ejecutar la funcion')
        print() # esto me hace un salto de linea, pues me imprime algo vacio
    return funcion_decorada


@decorador
def mostrar_mensaje():
    print('Hola desde la funcion mostrar_mensaje')

mostrar_mensaje()

"""
Otra forma de hacerlo (pero no es la mas optima o adecuada)es:

def mostrar_mensaje():
    print('Hola desde la funcion mostrar_mensaje')

mensaje = mostrar_mensaje()
mensaje()
"""

@decorador
def imprimir():
    print('Mostrar impresion')

imprimir()

# Decorador con funcion que tiene argumentos variables

def my_decorator(func):
    def func_dec(*args, **kwargs): # Se escriben los args porque la funcion que usaremos dentro de este bloque de codigo tiene parametros arbitrarios. Debemos indicarlo tanto a esta parte como a la func que tenemos como parametro inicialmente
        print('Antes de ejecutar la funcion')
        func(*args, **kwargs)
        print('Despues de ejecutar la funcion')
        print() # esto me hace un salto de linea, pues me imprime algo vacio
        
    return func_dec

@my_decorator
def sumar(a, b):
    print(a+b)

sumar(5,6)

@my_decorator
def potencia(base = 5, exponente = 3):
    print(base**exponente)

potencia()
