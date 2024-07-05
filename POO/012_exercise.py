class Animal:
    def comer(self):
        print('El animal esta comiendo')

class Mamifero(Animal):
    def amamantar(self):
        print('El animal esta ammantando')


class Ave(Animal):
    def volar(self):
        print('El animal esta volando')


class Murcielago(Mamifero, Ave):
    pass

murcielago = Murcielago()
murcielago.amamantar()
murcielago.volar()
murcielago.comer()

print('\n')

ave = Ave()
ave.comer()
ave.volar()
    