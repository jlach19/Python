### HERENCIA ###
class Persona: # Aqui se puede escribir Persona(object) ya que object es una clase que este es la clase padre de todo pero como Persona es la clase padre entonces podemos dejarlo como Persona y ya, pues no hereda mas que los metodos y atributos que estan en la clase object y se sobre entiende. 
    def __init__(self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
    
    def hablar(self):
        print(f'{self.nombre} esta hablando')

class Empleado(Persona):
    def __init__(self, nombre, edad, nacionalidad, trabajo, salario):
        super().__init__(nombre, edad, nacionalidad)
        self.trabajo = trabajo
        self.salario = salario
    
    '''
    Si aqui hiciera nuevamente un metodo llamado "hablar" estaria reescribiendo el de la clase padre
    '''
class Estudiante(Persona):
    def __init__(self, nombre, edad, nacionalidad, materia, universidad):
        super().__init__(nombre, edad, nacionalidad) # toma los atributos de la clase padre (Persona)
        self.materia = materia
        self.universidad = universidad

class Artista:
    def __init__(self, habilidad):
        self.habilidad = habilidad

    def mostrar_habilidad(self):
        return f'Mi habilidad es: {self.habilidad}' # Aqui estamos retornando un string

class EmpleadoArtista(Persona, Artista):
    def __init__(self, nombre, edad, nacionalidad, habilidad, empresa, salario):
        '''
        A diferencia de super(), cuando usamos la sintaxis de ClasePadre.__init__() debemos pasarle como argumento
        tambien la referencia de la clase actual.
        
        Mientras que super() ya automaticamente pasa la referencia y por eso no se lo decimos explicitamente
        '''
        Persona.__init__(self, nombre, edad, nacionalidad)
        Artista.__init__(self, habilidad)
        self.empresa = empresa
        self.salrio = salario
    
    def presentarse(self):
        return f'Mi nombre es {self.nombre}, {super().mostrar_habilidad().lower()} y trabajo en {self.empresa}' # Aqui estamos diciendo con super() que vamos a tomar la funcion mostar_habilidad que heredamos de la clase padre. Sin embargo, pudimos haber puesto el self porque no hemos agregado en esta clase un metodo que se llame mostrar_habilidad y por lo tanto este self hara referencia al metodo mostrar_habilidad que esta heredando.

class A:
    def hablar(self):
        print('Hola desde A')
class B:
    def hablar(self):
        print('Hola desde B')

class C(A):
    pass

class D(B):
    def hablar(self):
        print('Hola desde D')

class F(C, D): #Aqui el orden en que le pasemos la clases padres si importan porque hara que a la hora de llamar alguna de las funciones que se llamen iguales tomara en cuenta va ser de acuerdo al orden en que le pasemos las clases padres.Incluso, si dicha funcion no esta en esas clases padres y, si esas clases tambien heredan de otra entonces ira checkeando tambien desde el la primera Clase
    pass

class Adulto:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def __str__(self): # Estamos sobreescribiendo el metodo __str__ que esta en la clase object
        return f'Adulto: nombre: {self.nombre}, edad: {self.edad}'

class ExtranjeroAdulto(Adulto):
    def __init__(self, nombre, edad, origen):
        super().__init__(nombre, edad)
        self.origen = origen
    
    def __str__(self): #Aqui tuvimos que sobreescribir __str__ de la clase padre "Adulto"
        return super().__str__() + f', origen: {self.origen}'

jose = Persona('Jose', '23', 'Venezolano')
jose.hablar()

# Ejemplo de Herencia Simple
roberto = Empleado('Roberto', 23, "Venezolano", 'Programador', '10bs')
roberto.hablar()

#Ejemplo Herencia Multiples
ana = EmpleadoArtista('Ana', 23, "Venezolano",'Programador', 'IBM', 3000)
print(ana.presentarse())

herencia = issubclass(EmpleadoArtista, Persona)
print(herencia)

instancia = isinstance(ana, Persona) # Aqui es True porque ana es una instancia de Empleado artista pero EmpleadoArtista hereda caracteristicas de la clase Artista.
print(instancia)

senior = Adulto('Gonzalo', 60)
print(senior) # Aqui imprimimos lo del metodo __str__ de la clase Adulto, el cual reescribio el __str__ de la clase object. Tambien pudiera escribirse como senior.__str__()

senior_extranjero = ExtranjeroAdulto('Stan Lee', 50, 'China')
print(senior_extranjero)

### METODO DE RESOLUTCION DE ORDEN ##

f = F()
f.hablar()

# Puedo saber el mro con la funcion mro()
print(F.mro()) # me indicara el orden en que buscara el metodo o atributo que deseamos

# Si quiero una funcion especifica de alguna clase sin importar el mro hago NombreClase.metodo(objeto_instanciado)
D.hablar(f)