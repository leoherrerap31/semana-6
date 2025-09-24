def ejer1():

    num = int(input("Ingrese un numero mayor a 0: "))

    while num <= 0:
        num = int(input("Error. Ingrese un numero mayor a 0: "))

    i = 1 #valor inicial
    print()

    while i<=12:
        print(f"{num} x {i} = {num*i}")
        i+=1

def ejer2():

    sumaP = sumaI = 0
    while True:
        num = int(input("Ingrese numero (0 salir): "))

        if(num == 0):
            break

        if(num < 0):
            print("Error. No ingrese un numero negativo.")
            continue
        if num % 2 == 0:
            sumaP += num
        else:
            sumaI += num
    print("\nSuma de pares: ", sumaP)
    print("Suma de impares: ", sumaI)

def ejer3():

    filas = int(input("Ingrese cantidad de filas: "))
    columnas = int(input("Ingrese cantidad de columnas: "))
    print()
    i = 1

    while i <= filas:
        j = 1
        while j <= columnas:
            print("*", end=" ")
            j+=1
        print()
        i+=1

ejer3()



