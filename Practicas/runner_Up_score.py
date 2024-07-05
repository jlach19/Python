my_list = [2, 3, 6, 6, 5]
max_value = max(my_list)
print(max_value)

ocurrence = my_list.count(max_value) 
print(ocurrence)

for i in range(ocurrence):
    my_list.remove(max_value)

print(my_list)

my_list.sort()
print(my_list)