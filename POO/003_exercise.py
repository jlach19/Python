# RECTANGULO Y CUBO
class Rectangulo:
    def __init__(self, base, altura) -> None:
        self.base = base
        self.altura = altura
    
    def calcular_area(self):
        return self.base * self.altura

class Cubo:
    def __init__(self, ancho, alto, profundo):
        self.ancho = ancho
        self.alto = alto
        self.profundo = profundo

    def calcular_volumen(self):
        return self.ancho * self.alto * self.profundo

# Creando el rectangulo
base = int(input('Proporciona la base: '))
altura = int(input('Proporciona la altura: '))

rectangulo1 = Rectangulo(base, altura)
print(f'Area del rectangulo: {rectangulo1.calcular_area()}\n')

# Creando el cubo
ancho = int(input('Dame el ancho del cubo: '))
alto = int(input('Dame el alto del cubo: '))
profundo = int(input('Dame lo profundo del cubo: '))

cubo1 = Cubo(ancho, alto, profundo)
print(f'Volumen Cubo: {cubo1.calcular_volumen()}')

