### ARCHIVOS TXT ###

import os


txt_file = open("./my_file.txt")
leido = txt_file.read()
print(type(leido))
print(leido)
txt_file.close()

txt_file = open("./my_file.txt")
print(txt_file.read(15))
txt_file.close()

txt_file = open("./my_file.txt")
print(txt_file.readline()) # lectura de una linea 
print(txt_file.readline(10)) # me lee la linea pero con la cantidad de caracteres que le especifico
txt_file.close()

txt_file = open("./my_file.txt")
print(txt_file.readlines()) # me genera una lista donde cada elemento es un string de cada linea
txt_file.close()

#Otra forma de leer todas las lineas y meterlas en una lista es usando splitlines pero esta vez no me arrojara \n
txt_file = open("./my_file.txt")
print(txt_file.read().splitlines())
txt_file.close()

with open("./my_file.txt") as file:
    print(file.read().splitlines())


# Observemos ahora que las variables siguen conteniendo lo que se guardo a pesar de que se cerro la lectura

print(leido)

#os.remove("./my_file.txt")  Borra el archivo
 #Verifica si esta el archivo y si esta entonces lo borra, si no esta entonces imprime que no esta 
if os.path.exists('./files/example.txt'):
    os.remove('./files/example.txt')
else:
    print('The file does not exist')

txt_file = open("./my_file.txt", "a") # agrega al final otro contenido en el archivo
txt_file.write("\nMi segundo nombre es Lesmes")
txt_file.close()


with open("./file_escribir.txt", "w") as escrito:
    escrito.write("Hola\n") #Escribimos Hola en el archivo
    escrito.write("que tal\n") 
    escrito.writelines(["En varias\n", "lineas"])

with open('my_file.txt', 'r') as fp: 
    for line in fp:
        print(line)

### ARCHIVOS JSON ###
import json # Nos permite trabajar con archivos json

# Ejemplo de un archivo JSON
person_json = '''{
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}'''
# Pasamos el string de forma Json a un dict
person_dct = json.loads(person_json)
print(type(person_dct))
print(person_dct)
print(person_dct['name'])

json_file = open("./my_file.json", "w+")

json_test = {
    "name": 'Jose',
    'surname': 'Antolinez',
    'age': 22,
    'languages': ["Python", "Kotlin", "Java"]   
}

json.dump(json_test, json_file, indent=4) # Escribe sobre el archivo json_file lo que dice json_test (dict) con una identacion de 4 espacios

print(type(json.dumps(json_test, indent=4)))
print(json.dumps(json_test, indent=4)) # Aqui me genera una string en forma de JSON pasandole el dict json_test y lo mande a imprimir

json_file.close()

with open('./my_file.json') as my_other_file:
    for line in my_other_file.readlines():
        print(line)

with open('./my_file.json') as archivo:
    # Pasamos el archivo json para leerlo
    datos = json.load(archivo)
    print(type(datos))

#Aunque el archivo se cerro al salir del bloque with, la variable "datos" sigue existiendo
print(datos)

### ARCHIVOS CSV ###

import csv

with open('./my_file.csv') as csv_file:
    csv_reader = csv.reader(csv_file) # w use, reader method to read csv
    line_count = 0
    for row in csv_file.readlines():
        print(row, end = '') # el parametro 'end' significa el final de la cadena de texto que se va a imprimir, permitiendonos que no haga el salto de linea.
        
    print('')
    csv_file.seek(0) # me regresa el cursor al principio del archivo

    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Column names are :{", ".join(row)}')
            line_count += 1
        else:
            print(f'\t{row[0]} is a teachers. He lives in {row[1]}, {row[2]}.')
            line_count += 1
    print(f'Number of lines:  {line_count}')


with open('./my_file_new.csv', "w+", newline = '') as csv_file_new: # El newline es para que no haga un salto de linea entre cada fila
    csv_writer = csv.writer(csv_file_new)
    csv_writer.writerow(['name', 'surname', 'age', 'language'])
    csv_writer.writerow(['Jose', 'Antolinez', '22', 'Python'])
    csv_writer.writerow(['Frey', 'Contreras', '20', 'Java'])
