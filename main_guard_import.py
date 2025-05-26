import main_guard

print("\nEn archivo2:")
main_guard.saludar(__file__) # Esta linea se va ejecutar porque esta definida la funcion "saludar" fuera del if del main_guard. 