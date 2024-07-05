class Personaje:
    def __init__(self, nombre, fuerza, velocidad):
        self.nombre = nombre
        self.fuerza = fuerza
        self.velocidad = velocidad
    
    def __repr__(self):
        return f'{self.nombre} (Fuerza: {self.fuerza}, Velocidad: {self.velocidad})'
    
    def __add__(self, other):
        nuevo_nombre = self.nombre + "-" + other.nombre
        nueva_fuerza = ((self.fuerza + other.fuerza) / 2)**2
        nueva_velocidad = ((self.velocidad + other.velocidad) / 2)**2

        return Personaje(nuevo_nombre, nueva_fuerza, nueva_velocidad) #Observemos que podemos retornar la instancia de una clase

goku = Personaje('Goku', 100, 100)
vegeta = Personaje('Vegeta', 99, 99)
gogeta = goku + vegeta

print(gogeta)