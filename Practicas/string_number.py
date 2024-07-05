n = int(input())

my_tuple = tuple(range(1,n + 1))
string = ''

for i in my_tuple:
    i = str(i)
    string = string + i

print(string)