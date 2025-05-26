import os

def saludar(nombre_archivo=None):
    if nombre_archivo is None:
        # Si no se pasa argumento, usa el nombre de este archivo
        nombre = os.path.splitext(os.path.basename(__file__))[0]
    else:
        # Si se pasa argumento, úsalo
        nombre = os.path.splitext(os.path.basename(nombre_archivo))[0]
    print(f"¡Hola desde {nombre}!")

print("Este es un mensaje que siempre aparece")

if __name__ == '__main__':
    print("Este mensaje solo aparece cuando ejecuto main_guard directamente")
    saludar()