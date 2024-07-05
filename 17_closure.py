def operacion (a,b):
    # Definimos una funcion interna o anidada
    def sumar():
        return a + b

    #retorna la funcion
    return sumar # no lleva parentesis porque se llama a la funcion pero no se esta ejecutando 

# uso de la funcion

mi_funcion_closure = operacion(5,2)
print(f'Resultado de la funcion closure: {mi_funcion_closure()}') #los parentesis nos permiten ejecutar la funcion sumar que esta anidada

# Otra forma de llamar a la funcion
print(f'Resultado de la funcion closure de otra forma: {operacion(5,2)()}') # En el primer parentesis va la funcion mas externa y el segundo parentesis hace referencia a la funcion mas interna

# Usando funciones lambda
def operacion_lambda (a,b):
    # Definimos una funcion interna o anidada que sera lambda
    return lambda : a + b

print(f'Resultado de la funcion closure con funcion lambda: {operacion(5,2)()}')
