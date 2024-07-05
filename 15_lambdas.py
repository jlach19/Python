sum_two_values = lambda first_value, second_value: first_value + second_value
print(sum_two_values(2,4))
print((lambda a, b: a + b)(2,4)) # Funcion lambda invocada si misma sin guardarla en variable

mutiplicacion = lambda first_value, second_value: first_value * second_value 
print(f'El resultado de la multiplicacion es {mutiplicacion(2,4)}')

def es_par(num): 
    if num % 2 == 0:
        return True


numeros_pares = filter(es_par,range(1,11)) # Usamos filter con la funcion previamente definida
print(list(numeros_pares))

numeros_pares = filter(lambda num: num % 2 == 0,range(1,11)) # lo mismo que haber usado la funcion es_par pero ahora con lambda
print(list(numeros_pares))

# Funciones lambda sin argumentos
sin_argumento = lambda : 'funcion sin argumento'
print(f'llama a la funcion lambda sin argumento: {sin_argumento()}')

# Funciones lambda con valores por default
x = lambda a = 2, b = 3: a + b
print(f'El resultado de los argumentos por default es {x()}')
print(f'El resultado de los argumentos por default es {x(4,6)}')
print(f'El resultado de los argumentos por default es {x(b = 4)}')

# Funcion lambda con argumentos variables *args y **kwargs
y = lambda *args, **kwargs: len(args) + len(kwargs)
print(f'Resultado de lambda con argumentos variables {y(1,2,3, a = 5, b = 6)}')

#funciones con argumentos, con argumentos variables
ejemplo = lambda a,b,c=3, *args, **kwargs: a+b+ c  + len(args)+len(kwargs)
print(ejemplo(2,4,6, 8, 10, o = 3, p = 6))