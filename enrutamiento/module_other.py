def saludar(name):
    print('Hola', name)

# Importando a un modulo de una carpeta atras

import sys

answer = input("¿Estas en Windows o Linux?\nRespuesta: ").lower()

if answer == "windows":
    sys.path.append('E:\\Jose Lesmes Windows10\\Documents\\Cursos\\Curso de Python')
    sys.path.append('E:\\Jose Lesmes Windows10\\Documents\\Cursos\\Curso de Python\\atras')
elif answer == "linux":
    sys.path.append('/home/j_lesmes/Documentos/Cursos/Python')
    sys.path.append('/home/j_lesmes/Documentos/Cursos/Python/atras')
else: 
    raise ValueError(f'{answer} no es un una respuesta valida')

print(sys.path)

import mymodule, modulo_atras as modulito # me dice aqui como si hubiera un error pero al final si sirve

modulito.acceso()