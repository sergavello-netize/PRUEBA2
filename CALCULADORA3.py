def pedir_numero(mensaje):

    while True:
        try:
            numero=int(input(mensaje))
            return numero
        except ValueError:
            print('except activado')

def numero_mayor_que_cero(mensaje):

    while True:

        try:
            numero=int(input(mensaje))
            if numero > 0:
                return numero
            else:
                print('El numero debe ser mayor a 0')
        except ValueError:
            print('Except activado')

def suma(n1, n2):
    resultado=n1+n2
    return resultado
def resta(n1, n2):
    resultado=n1-n2
    return resultado
def multi(n1, n2):
    resultado=n1*n2
    return resultado
def div(n1, n2):
    resultado=n1/n2
    return resultado
def imprimir_algo(algo):
    print(f'El resultado es {algo}')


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

                print('------------SUMA--------------')
                num1=pedir_numero('Ingrese el primer numero')
                num2=pedir_numero('Ingrese el segundo numero')
                imprimir_algo(suma(num1, num2))

            case 2:
                print('------------RESTA--------------')
                num1=pedir_numero('Ingrese el primer numero')
                num2=pedir_numero('Ingrese el segundo numero')
                imprimir_algo(resta(num1,num2))

            case 3:
                print('------------MULTIPLICACION--------------')
                num1=pedir_numero('Ingrese el primer numero')
                num2=pedir_numero('Ingrese el segundo numero')
                imprimir_algo(multi(num1,num2))

            case 4:
                print('------------DIVISION--------------')
                num1=pedir_numero('Ingrese el primer numero')
                num2=numero_mayor_que_cero('Ingrese un numero mayor que 0')
                imprimir_algo(div(num1,num2))

            case 5:

                print('adios')
                menu=False

        
    except ValueError:
        print('activado el except')