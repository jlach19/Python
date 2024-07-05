### CLASES Y OBJETOS ### 

#Esta es una clase pero con atributos estaticos
class CelularEstatico():
    # Atributos de la clase
    marca = "Samsung"
    modelo = "S23"
    camara = "48MP"

# Clase con atributos de instancia
class Celular:
    '''
    Esta es una metodo especial que hace que cada vez que instanciemos
    esta clase se ejecutara dicha metodo
    Se ejecuta automaticamente al hacer la instanciacion
    '''
    def __init__(self, marca, modelo, camara):
        self.brand = marca # Atributo "brand" del objeto que se cree tendra el valor de "marca"
        self.model = modelo
        self.camera = camara
    
    def llamar(self):
        print(f'Estas haciendo una llamada desde un: {self.model}')
    
    def cortar(self):
        print(f'Cortaste la llamada desde un: {self.model}')


celular1 = CelularEstatico() # Hago una instancia de la clase "CelularEstatico" y creo el objeto "celular1"

print(celular1) # Al hacer esto me imprime por consola que es un objeto y la direccion en memoria

# Impresion de los atributos del celular
print(celular1.marca) # Impresion de marca del celular
print(celular1.modelo) # Impresion del modelo del celular
print(celular1.camara) # Impresion de la resolucion de la camara

# Puedo hacer varias instancias de la clase "CelularEstatico"
celular2 = CelularEstatico()
celular3 = CelularEstatico()
celular4 = CelularEstatico()

# Puedo cambiar alguna de las propiedades del objeto que creo
celular2.modelo = "S24 Ultra"
print(celular2.modelo)

# Creando objetos con Clases cuyos atributos son de instancia
movil1 = Celular("Samsung", "S23", "48MP")
print(f"La marca de el movil1 es {movil1.brand}")

movil2 = Celular("Apple", "Iphone 15 Pro", "96MP")
print(f"{movil2.model} es el modelo de movil2")

movil1.llamar()
movil2.cortar()
Celular.cortar(movil2) # Otra forma de aplicar los metodos. NO ES EL MAS COMUN

# Agregando atributos a los objetos (pero no a la clase)
movil1.numero = '04149749777'
print(movil1.numero)


