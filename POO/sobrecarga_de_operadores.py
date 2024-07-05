class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __add__(self, other):
        '''
        Podemos ver que este metodo puede funcionar de la siguiente manera

        Tenemos dos objetos: obj1 y obj2

        Si hacemos obj1 + obj2, la funcion actua como
        obj1.__add__(obj2)

        Entonces, el metodo __add__ es del objeto obj1 y a ese metodo se le esta pasando OTRO objeto que es obj2.

        Es decir, que self hace referencia a obj1 y other hace referencia a obj2
        '''
        return self.nombre + other.nombre
    
    def __sub__(self, other):
        return self.edad - other.edad

persona1, persona2 = Persona('Jose', 30), Persona('Gerardo', 23)
print(persona1 + persona2 + " " + str(persona1 - persona2))