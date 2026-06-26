def pedir_numero_valido (mensaje):

    while True:
        try:
            nummero= int(input(mensaje))
            return nummero
        except ValueError:
            print("except activado")



def pedir_numero_mayor_a_0 (mensaje):

    while True:
        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("except activado")

def suma (num1, num2):
    return num1 + num2

def resta (num1, num2):
    return num1 - num2

def multiplicacion (num1, num2):
    return num1 * num2

def division (num1, num2):
    return num1/num2

def imprimir (algo):
    print(f'El resultado es {algo}')

def menu():

    menu1 = True

    while menu1:

        print("----MENU OPERACIONES---")
        print("1.- sumar")
        print("2.- restar")
        print("3.- multiplicar")
        print("4.- dividir")
        print("5.- Salir")
        opcion = pedir_numero_valido("elija una opcion")

        match opcion:

            case 1:
                n1= pedir_numero_valido("Ingrese el primer numero")
                n2= pedir_numero_valido("Ingrese el segundo numero")
                imprimir(suma(n1, n2))

            case 2:
                n1= pedir_numero_valido("Ingrese el primer numero")
                n2= pedir_numero_valido("Ingrese el segundo numero")
                imprimir(resta(n1,n2))

            case 3:
                n1= pedir_numero_valido("Ingrese el primer numero")
                n2= pedir_numero_valido("Ingrese el segundo numero")
                imprimir(multiplicacion(n1,n2))

            case 4:

                n1= pedir_numero_valido("Ingrese el primer numero")
                n2= pedir_numero_mayor_a_0("Ingrese un numero mayor a 0")
                imprimir(division(n1,n2))

            case 5:

                print("adios")
                menu1=False

            case _:

                print('opcion invalida case_ activado')

menu()