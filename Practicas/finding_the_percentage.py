if __name__ == '__main__':

    n = int(input())
    student_marks = dict()

    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line)) # Aqui el map lo que va hacer es convertir los elementos de "line" en numeros de puntos flotantes (decimales) y luego el objeto devuelto por map sera convertido a una lista
        student_marks[name] = scores

    query_name = input()
    ans = sum(student_marks[query_name]) / 3
    print(f'{ans:.2f}')