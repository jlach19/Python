## EJERCICIO DE SOBREESCRITURA DE METODO __str__()

class Vehiculo:
    def __init__(self, color: str, ruedas: int):
        self.color = color
        self.ruedas = ruedas
    
    def __str__(self) -> str:
        return f'Vehiculo [color: {self.color}, ruedas: {self.ruedas}]'

class Coche(Vehiculo):
    def __init__(self, color: str, ruedas:int, velocidad: int):
        super().__init__(color, ruedas)
        self.velocidad = velocidad
    
    def __str__(self) -> str:
        return super().__str__() + f' Coche [velocidad: {self.velocidad} km/hr]'
    
class Bicicleta(Vehiculo):
    def __init__(self, color: str, ruedas:int, tipo: str):
        super().__init__(color, ruedas)
        self.tipo = tipo
    
    def __str__(self) -> str:
        return super().__str__() + f' Tipo [tipo: {self.tipo}]'

vehiculo = Vehiculo('Rojo', 4)
print(vehiculo)

coche = Coche('Rojo', 4, 200)
print(coche)

bici = Bicicleta('Rojo', 4, 'Montaña')
print(bici)

