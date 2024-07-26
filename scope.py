seleccion = int(input("Dime el numero de codigo que desea ejecutar: "))

if seleccion == 1:
    def d():
        animal = "elephant"
        def e():
            nonlocal animal # Aqui estoy haciendo que la variable animal que vamos usar en esta funcion no se tome como local y por lo tanto acceder al valor de animal previamente declarado
            animal = "giraffe" 
            print("Inside nested function: " + animal)

        print("Before calling function: " + animal)
        e()
        print("After calling function: " + animal)

    animal = "camel"
    d()
    print("Global animal: " + animal)

elif seleccion == 2:
    greek = "alpha"
    print("greek es: " + greek, id(greek))

    def b():
        greek = "beta"
        print("Inside local: " + greek, id(greek))

        def c():
            greek = "gamma"
            print("Enclosed: " + greek, id(greek))

        c()
        print("Inside local: End of local scope: " + greek, id(greek))
    
    b()
    print("Global after local execution: greek: " + greek, id(greek))
elif seleccion == 3:
    country = "USA"
    print("Country name: " + country)
    print(globals()) ## esto devuelve en un diccionario las variables globales
    print("".center(15, '-'))

    def b():
        country = "Germany"
        print("Country name: " + country)
        print(locals())
    
    b()
    print("Country name: " + country)
elif seleccion == 4:
    #create a function:
    def myfunction():
      global x
      x = "hello"

    #execute the function:
    myfunction()

    #x should now be global, and accessible in the global scope.
    print(x)