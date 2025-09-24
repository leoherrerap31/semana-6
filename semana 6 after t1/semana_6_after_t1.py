def ejer1():

    edad = int(input("Ingrese una edad: "))

    if edad >= 18:
        print("Puede votar: ")
        if edad >= 25:
            print("Puede ser candidato a un cargo politico")
        else:
            print("No puede ser candidato a un cargo politico")
    else:
        print("No puede votar.")

def ejer2():
    num = int (input("Ingrese un numero entero: "))
    suma = 0
    print()

    for i in range(1,num+1):
        print(i)

        if i % 2 == 0:
            suma += i
    print("\nSuma de pares: ", suma)

def ejer3():
    cant = int(input("Ingrese la cantidad de numeros: "))
    par = impar = cero = 0

    print()

    for i in range (1,cant+1):
        num = int(input(f"Ingrese numero {i}: "))

        if(num % 2 == 0):
            par += 1
        elif num % 2 == 0:
            cero += 1
        else:
            impar += 1
    print("\nCantidad de pares: ", par)
    print("Cantidad de impares: ", impar)
    print("Cantidad de ceros: ", cero)

ejer3()