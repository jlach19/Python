my_list_original = [35 , 24 , 62, 52, 30, 30 , 17]
my_list = [i for i in my_list_original]
print(my_list)

my_list.clear() 
my_list = [i for i in range(8)]
print(my_list)

language = 'Python'
lst = [i for i in language]
print(type(lst)) 
print(lst)

my_list.clear() 
my_list = [i + 1 for i in range(8)]
print(my_list)

my_list.clear() 
my_list = [i * 2 for i in range(8)]
print(my_list)

numbers = [(i, i * i) for i in range(11)] # Genera una lista de tuplas
print(numbers)

# Con alguna funcion 

def sum_five(number):
    return number + 5

my_list.clear() 
my_list = [sum_five(i) for i in range(8)]
print(my_list)


even_numbers = [i for i in range(21) if i % 2 == 0]  
print(even_numbers)

odd_numbers = [i for i in range(21) if i % 2 != 0]
print(odd_numbers)
numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
positive_even_numbers = [i for i in range(21) if i % 2 == 0 and i > 0]
print(positive_even_numbers)

upper_language = [i.upper() for i in language]
print(upper_language)