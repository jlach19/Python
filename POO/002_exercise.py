# EJERCICIO ARITMETICA
class Aritmetica:
    '''
    Clase Aritmetica para realizar las operaciones elementales
    '''

    def __init__(self, operando_a, operando_b):
        self.operando_a = operando_a
        self.operando_b = operando_b
    
    def sumar(self):
        return self.operando_a + self.operando_b

    def restar(self):
        return self.operando_a - self.operando_b

    def multiplicar(self):
        return self.operando_a * self.operando_b
    
    def division(self):
        return self.operando_a / self.operando_b


aritmetica1 = Aritmetica(5, 3)
print(f'La suma es: {aritmetica1.sumar()}')
print(f'La resta es: {aritmetica1.restar()}')
print(f'El producto es: {aritmetica1.multiplicar()}')
print(f'La division es: {aritmetica1.division():.2f}') # el :.2f signfica que quiero solo dos puntos flotantes(decimales)
