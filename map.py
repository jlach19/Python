num_1 = [1, 2, 3, 4]
num_2 = []

for i in num_1:
    num_2.append(i * 2)


num_3 = list(map(lambda x : x * 2, num_1)) # Aqui no me va cambiar la lista original porque los valores primitivos son pasados por valor
print(num_1)
print(num_2) # Transformo cada elemento con un for para que itere sobre el.
print(num_3)

num_4 = list(map(lambda x, y : x + y, num_1, num_3))
print(num_4)

# Transformando de una lista de diccionario a otro tipo

items = [
    {
        'producto': 'arroz',
        'price': 100
    },
    {
        'producto': 'pasta',
        'price': 200
    },
    {
        'producto': 'caraota',
        'price': 300
    }
]

result = list(map(lambda item : item['price'], items)) # una lista de los precios de los productos
print(result)

# Añadiendo impuestos a nuestro items
def add_taxes(item):
    '''Debo hacerlo de la siguiente forma para utilizar otra referencia en memoria y asi no modificar el original
    Esto es debido a que los diccionarios son pasados por referencia
    '''
    new_item = item.copy()
    new_item['taxes'] = new_item['price'] * 0.19
    return new_item

con_taxes = list(map(add_taxes, items))

print(f'Sin taxes:\n{items}') 
print(f'Con taxes: \n{con_taxes}')
