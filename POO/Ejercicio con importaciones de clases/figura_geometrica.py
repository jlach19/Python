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