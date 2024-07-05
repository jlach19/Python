class Vehiculo:
    def sonido(self):
        pass
class Carro(Vehiculo):
    def sonido(self):
        return 'Run-Run'
    
class Tren(Vehiculo):
    def sonido(self):
        return 'Chu-Chu'

class Gato:
    def sonido(self):
        return 'Miau'

class Perro:
    def sonido(self):
        return 'Guau'

def hacer_sonido(animal):
    print(animal.sonido())

gato = Gato()
perro = Perro()

print(perro.sonido())
print(gato.sonido())
print()
hacer_sonido(gato)
hacer_sonido(perro)

print()

carro = Carro()
tren = Tren()
print(carro.sonido())
print(tren.sonido())


