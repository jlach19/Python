class Persona:
    # __init__ es el constructor de la clase
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    # __str__ sera para retornar la representacion de un objeto en una cadena de texto, por default sera la ubicacion del objeto en memoria
    def __str__(self):
        return f'Persona de nombre {self.nombre} y edad {self.edad}'

    # Para reconstruir el objeto. Para ser llamado se usa la funcion repr(objeto)
    def __repr__(self):
        # La sintaxis es:
        # <nombre_clase>(<primer_argumento>,<segundo_argumento>,...)
        # Otra forma seria:
        # <nombre_clase>(<nombre_primer_parametro>=<primer_argumento>,<nombre_segundo_parametro>=<segundo_argumento>,...)
        # Los string deben estar entre comillas.
        return f'Persona("{self.nombre}", {self.edad})' 
    
    '''
    La diferencia entre __str__ y __repr__ es que el primero devuelve una 
    cadena lejible por humanos del objeto. Mientras que el segundo devuelve
    una representacion mas tecnica y detallada
    '''
    # sobrecarga de operadores
    def __add__(self, otro):
        return Persona(self.nombre + otro.nombre, self.edad + otro.edad)

jose = Persona('Jose', 23)
print(jose)

representacion = repr(jose)
resultado = eval(representacion) # con eval lo que hacemos es que recrea el objeto segun la representacion. Por lo tanto, resultado es un objeto con los datos que nos esta indicando la variable representacion. Mientras que representacion es un string.
# eval toma una cadena de texto que contiene una expresion Python validad y la ejecuta como si fuera codigo Python
print(resultado)

gerardo = Persona('Gerardo', 23)
combinacion = jose + gerardo
print(combinacion.nombre)
print(combinacion.edad)
