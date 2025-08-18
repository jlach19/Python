class MiClase:
    def __init__(self):
        self._atributo_privado = 'Valor 1'
        self.__atributo_muy_privado = 'Valor 2'
    
    def __hablar():
        print('Hola ¿como estas?')

class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad
    
    def get_nombre(self):
        return self._nombre
    
    def set_nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

class Producto:
    def __init__(self, precio_inicial):
        self._precio = precio_inicial

    @property
    def precio(self):
        """Getter: Obtiene el precio del producto."""
        print("Obteniendo el precio...") #OPCIONAL

        # OBLIGATORIO
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        """Setter: Establece un nuevo precio."""

        # OPCIONAL
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        print("Estableciendo el precio...")

        #OBLIGATORIO
        self._precio = nuevo_precio

    @precio.deleter
    def precio(self):
        """Deleter: Elimina el precio del producto."""
        print("Eliminando el precio...") # OPCIONAL
        del self._precio
        # O podrías establecerlo en None, según tu lógica de negocio
        # self._precio = None

        
    
objeto = MiClase()
print(objeto._atributo_privado)

# print(objeto.__atributo_muy_privado) # No podremos acceder porque es muy privado
# objeto.__hablar() # no podremos acceder porque es privado

#! GETTERS Y SETTERS
jose = Persona('Jose', 23)
nombre = jose.get_nombre()
print(nombre)

jose.set_nombre('Lesmes')
nombre = jose.get_nombre()
print(nombre)

# Observemos que se pueden modificar los atributos privados
gerardo = Persona('Gerardo', 23)
gerardo._nombre = 'Enrique'
print(gerardo._nombre)

#! GETTERS Y SETTERS MEJOR IMPLEMENTADOS Y CON DELETER
print("\n" + "GETTERS Y SETTERS MEJOR IMPLEMENTADOS Y CON DELETER".center(60, '-')+ "\n")
mi_producto = Producto(15.99)
print(f"{mi_producto.__dict__}")
print(f"El precio actual es: {mi_producto.precio}")

mi_producto.precio = 19.50
print(f"El nuevo precio es: {mi_producto.precio}")

del mi_producto.precio

mi_producto.nombre = "pieza"
setattr(mi_producto, "iva", 0.16)
print("\n" + mi_producto.nombre + " " + str(mi_producto.iva))

print(f"\nAtributos del producto:\n{mi_producto.__dict__}") # No aparece el atributo de precoi porque fue eliminado