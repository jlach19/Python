def saludar(name):
    print('Hola', name)

# Importando a un modulo de una carpeta atras

import sys
sys.path.append('E:\\Jose Lesmes Windows10\\Documents\\Cursos\\Curso de Python')

print(sys.path)

import mymodule

# Importando un modulo de una carpeta atras

sys.path.append('E:\\Jose Lesmes Windows10\\Documents\\Cursos\\Curso de Python\\atras')

print(sys.path)

import modulo_atras as modulito # me dice aqui como si hubiera un error pero al final si sirve

modulito.acceso()