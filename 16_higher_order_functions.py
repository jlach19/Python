from functools import reduce


def sum_one (value): 
    return value + 1 


def sum_two_values_and_add_one (first_num, second_num):
    return sum_one(first_num + second_num)

def sum_five (value): 
    return value + 5

def sum_two_values_and_add_value (first_num, second_num, f_sum):
    return f_sum(first_num + second_num)

print(sum_two_values_and_add_one(5,2))
print(sum_two_values_and_add_value(5,2,sum_five))

def square(x):          # a square function
    return x ** 2

def cube(x):            # a cube function
    return x ** 3

def absolute(x):        # an absolute value function
    if x >= 0:
        return x
    else:
        return -(x)

def higher_order_function(type): # a higher order function returning a function
    if type == 'square':
        return square
    elif type == 'cube':
        return cube
    elif type == 'absolute':
        return absolute

result = higher_order_function('square')
print(result(3))       # 9
result = higher_order_function('cube')
print(result(3))       # 27
result = higher_order_function('absolute')
print(result(-3))      # 3

# Funciones de orden superior integradas en python 
numbers = [2,5,10,21]
def multiply_two (number):
    return number * 2

print(list(map(multiply_two, numbers))) # map recibe un iterable y una funcion, donde a cada elemento del interable se le va a aplicar la funcion, retornando finalmente un objeto (en este caso el objeto lo pasamos a lista)

print(list(map(lambda number: number * 2, numbers))) # Lo mismo pero con lambda

def filter_grater_thar_ten(num):
    if num > 10:
        return True
    return False


print(list(filter(filter_grater_thar_ten, numbers)))
print(list(filter(lambda num: num > 10, numbers)))

print(reduce(lambda x, y: x + y, numbers))

