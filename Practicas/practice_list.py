if __name__ == '__main__':
    N = int(input())
    my_list = list()
    
    for i in range(N):
        operation, *elements = input().split()
        elements = list(map(int, elements))
        
        if operation == "insert":
            my_list.insert(elements[0], elements[1])
        elif operation == "print":
            print(my_list)
        elif operation == "remove":
            my_list.remove(elements[0])
        elif operation == "append":
            my_list.append(elements[0])
        elif operation == "sort":
            my_list.sort()
        elif operation == "pop":
            my_list.pop()
        elif operation == "reverse":
            my_list.reverse()
        
        