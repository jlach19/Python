import functools

numbers = [1, 2, 3, 4]

def accum(counter, item):
  print('counter => ',counter)
  print('item => ',item)
  return counter + item

result = functools.reduce(accum, numbers)

print(result)

numeros = [1, 2, 3]
suma = functools.reduce(lambda acum, x: acum + x, numeros, 10)
print(suma)

palabras = ["Hola", " ", "mundo", "!"]
frase = functools.reduce(lambda acum, s: acum + s, palabras)
print(frase)  # Output: "Hola mundo!"

print(__name__)