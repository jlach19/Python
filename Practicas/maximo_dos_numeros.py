def max_dos_numeros(num_1, num_2):
    if (num_1 > num_2):
        return num_1
    elif num_2 > num_1:
        return num_2
    elif num_1 == num_2:
        return 'Los numeros son iguales'
        
    
resultado = max_dos_numeros(3,4)
print(resultado)