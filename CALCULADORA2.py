def pedir_numero(mensaje):
    while True:
        try:
            numero=int(input(mensaje))
            return numero
        except ValueError:
            print('except activado')

def numero_mayor_que_0 (mensaje):
    while True:
        try:
            numero=int(input(mensaje))
            if numero > 0:
                return numero
            else:
                print('el numero debe ser mayor que 0')
        except ValueError:
            print('except activasdo')

def suma (num1, num2):
    return num1 + num2

def resta (num1, num2):
    return num1 - num2

def multiplicacion (num1, num2):
    return num1 * num2

def division (num1, num2):
    return num1 / num2

def imprimir(algo):
    print(f'El resultado es {algo}')

def cases():
    n1=pedir_numero('Ingrese el primer numero')
    n2=pedir_numero('ingrese el segundo numero')
    return n1, n2
    

def menu_activo ():
    menu=True
    while menu:
        try:
            print('-------MENU-------')
            print('1.-Suma')
            print('2.-Resta')
            print('3.-multiplicacion')
            print('4.-division')
            print('5.-Salir')
            opcion=pedir_numero('Ingrese una opcion')
            match opcion:
                case 1:
                    n1=pedir_numero('Ingrese el primer digito')
                    n2=pedir_numero("ingrese el segundo digito")
                    imprimir(suma(n1, n2))

                case 2:
                    n1, n2 = cases()
                    imprimir(resta(n1, n2))

                case 3:
                    n1, n2 = cases()
                    imprimir(multiplicacion(n1, n2))

                case 4:
                    n1=pedir_numero('Ingrese el primer digito')
                    n2=numero_mayor_que_0('ingrese un numero mayor que 0')
                    imprimir(division(n1,n2))
                case 5:
                    print("adios")
                    menu=False
                case _:
                    print("opcion incorrecta case_ activado")

        except ValueError:
            print('except activado')

menu_activo()