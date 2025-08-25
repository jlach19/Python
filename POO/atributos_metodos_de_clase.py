class Persona:
    # Atributo de clase
    contador_persona = 0

    def __init__(self, nombre, apellido):
        # Incremento de atributo de clase
        Persona.contador_persona += 1

        # Atributos de instancia
        self.name = nombre
        self.last_name = apellido
    
    # Metodo de instancia 
    def mostrar_persona(self):
        print(f'La persona se llama: {self.name} {self.last_name}')
    
    # Metodos de clase
    @staticmethod
    def get_contador_persona_estatico():
        return Persona.contador_persona

    @classmethod
    def get_contador_persona(cls):
        print(f'Total de personas creadas: {cls.contador_persona}')

if __name__ == '__main__':
    # Creando Primer objeto
    persona1 = Persona('Jose', 'Lesmes')
    persona1.mostrar_persona()
    print(f'Tenemos {Persona.contador_persona} persona creada\n')

    # Creando segunda personaa
    persona2 = Persona('Gerardo', 'Enrique')
    persona2.mostrar_persona()
    print(f'Tenemos {Persona.get_contador_persona_estatico()} personas creadas\n')

    Persona.get_contador_persona()



    

