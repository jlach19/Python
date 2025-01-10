# TYPE HINTS

# Funcion sin type hints
def get_full_name_without_types_hints(first_name, last_name):
    full_name = first_name.title() + " " + last_name.title()
    return full_name

print("Este es el ejemplo sin usar types hints --> ",end="")
print(get_full_name_without_types_hints("john", "doe"))

# Funcion con type hints

def get_full_name_with_type_hints(first_name: str, last_name: str):
    full_name = f"{first_name.title()} {last_name.title()}"
    return full_name

print("Este es el ejemplo usando types hints --> ",end="")
print(get_full_name_with_type_hints("john", "doe"))

# esta funcion define un elemento que esta declarado como una list y que cada elemento es de tipo str
def process_items(items: list[str]):
    for item in items:
        print(item)

'''
Esta funcion indica que items_t es una tupla de tres elementos donde los dos primeros son e tipo int y el ultimo es de tipo str.
Mientras que items_s es de tipo set y sus elementos son de tipo bytes. 
'''
def process_items(items_t: tuple[int, int, str], items_s: set[bytes]):
    return items_t, items_s

"""
prices es un dict donde la clave es de tripo str y el value es de tipo float.
"""
def process_items(prices: dict[str, float]):
    for item_name, item_price in prices.items():
        print(item_name)
        print(item_price)

# item es o de tipo int o de tipo str, la bara vertical ( | ) nos indica esa union de tipos.
def process_item(item: int | str):
    print(item)

"""
Esta funcion me dice que el parametro name puede ser None, pero que esta establecido por defecto como None.
Es decir, que podemos llamar a la funcion sin argumentos ya que tomara como valor None por defecto.
"""
def say_hi(name: str | None = None):
    print(f"Hey {name}!")

say_hi()

"""
Esta funcion no tiene por defecto a None, sin embargo, puede ser None.
Lo que me obliga a que necesariamente debo pasarle argumentos a la funcion.
"""
def say_hi_not_none_default(name: str | None):
    print(f"Hey {name}!")

say_hi_not_none_default(None)
