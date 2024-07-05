class Auto:
    def __init__(self):
        self._estado = 'apagado'
    
    def encender(self):
        self._estado = 'encendido'
        print('El auto esta encendido')
    
    def conducir(self):
        if self._estado == 'apagado':
            self.encender() # Aqui observemos que se invoco al metodo encender por medio del self porque es un metodo de la misma clase
        
        print('Conduciendo')

mi_auto = Auto()
mi_auto.conducir() # Aqui hay abstraccion porque con un simplem metodo existe un proceso interno dentro de la clase un poco mas complejo