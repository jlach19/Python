# Excepciones

number_one = 5
number_two = '1'

# try except

try:
    #Codigo que se intenta ejecutar
    print(number_one + number_two)
    print('No se ha producido un error')
except:
    # se ejecuta si hay un tipo de error dentro del bloque try
    print('Se ha producido un error')

resultado = None
a = 10
b = 0

try: 
    resultado = a / b
except:
    print('Se ha producido un error')

print(f'Resultado: {resultado}')
print('Continuamos... \n') 

# try except else (opcional)

try:
    print(number_one + number_two)
    print('No se ha producido un error')
except:
    print('Se ha producido un error')
else:
    # Se ejecuta si no se produce una excepcion
    print('La ejecucion continua correctamente')

# try except else finally (opcional)

try:
    print(number_one + number_two)
    print('No se ha producido un error')
except:
    print('Se ha producido un error')
else:
    # Se ejecuta si no se produce una excepcion
    print('La ejecucion continua correctamente')
finally:
    # Siempre se ejecuta
    print('La ejecucion continua')

# excepciones por tipo

try:
    print(number_one + number_two)
    print('No se ha producido un error')
except TypeError: # captura solo los errores de forma TypeError
    print('Se ha producido un error')

# Pueden haber varios except de acuerdo al tipo de error

try:
    print(number_one + number_two)
    print('No se ha producido un error')
except ValueError: # Captura los errores de forma ValueError
    print('Se ha producido un error')
except TypeError: # captura solo los errores de forma TypeError
    print('Se ha producido un error')

# Captura de la informacion de la excepcion.

try:
    print(number_one + number_two)
    print('No se ha producido un error')
except ValueError as error: # error es una variable donde se guardara el error
    print(error)
except Exception as exceptionError: # es cualquier otra excepcion. La clase base es Exception
    print(exceptionError)
# Observemos que siempre debemos escribir de primero las clases mas hijas hasta las mas padres

def divide_by(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0
    except Exception as e:
        print(e, 'Something went wrong!')

ans = divide_by(10,0)
print(ans)

