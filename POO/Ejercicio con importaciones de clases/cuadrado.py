# Importacion de clases
from figura_geometrica import FiguraGeometrica
from color import Color

class Cuadrado(FiguraGeometrica, Color):
    def __init__(self, lado, color): # Aqui debemos colocar LOS PARAMETROS DE ESTA CLASE HIJA

        # Aqui llamamos los atributos de las clases padres segun los argumentos que le pasemos a cada parametro
        FiguraGeometrica.__init__(self, lado, lado) 
        Color.__init__(self, color)

    def area(self):
        return self._alto * self._ancho
    
    def __str__(self):
        '''
        Aqui como estamos usando __str__ debemos espcificar la clase padre porque hay mas de una y ademas en el argumento debemos pasarle la r
        eferencia, por lo tanto le añadimos "self" porque debemos especificarle los atributos y metodos de la instancia de la clase hija.

        Mientras que son super() no es necesario añadirle el "self" porque este metodo ya automaticamente pasa la instancia actual, permitiendo 
        que __str__ de la clase padre tenga inmediatamente los atributos y metodos de la instancia actual (incluso si alguno de estos atributos 
        y metodos no estan definidos en la clase padre) 
        '''
        return 'El cuadrado tiene ' + FiguraGeometrica.__str__(self) + ', ' + Color.__str__(self).lower() + f' y su area es de {self.area()}'