class FiguraGeometrica:
    def __init__(self, alto, ancho) -> None:
        self._alto = alto
        self._ancho = ancho

    @property
    def alto(self):
        return self._alto
    
    @alto.setter
    def alto(self, alto):
        self._alto = alto

    @property
    def ancho(self):
        return self._ancho
    
    @ancho.setter
    def ancho(self, ancho):
        self._ancho = ancho
    
    def __str__(self):
        return f'de alto {self._alto} y ancho {self._ancho}'

class Color:
    def __init__(self, color):
        self._color = color
    
    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, color):
        self._color = color
    
    def __str__(self):
        return f'Su color es {self._color}'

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
    

class Rectangulo(FiguraGeometrica, Color):
    def __init__(self, alto, ancho, color):
        FiguraGeometrica.__init__(self, alto, ancho)
        Color.__init__(self, color)

    def area(self):
        return self._alto * self._ancho
    
    def __str__(self):
        return 'El rectangulo tiene ' + FiguraGeometrica.__str__(self) + ', ' + Color.__str__(self).lower() + f' y su area es de {self.area()}'

cuadrado = Cuadrado(5, 'Rojo')
print(cuadrado)

rectangulo = Rectangulo(4, 4, 'Azul')
print(rectangulo)
rectangulo.ancho, rectangulo.alto, rectangulo.color = 2, 3, 'amarillo'
print('Modificado: ' + str(rectangulo))