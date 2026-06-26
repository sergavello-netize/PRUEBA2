menu=True


estudiantes = [
    {
        'codigo':'EST001',
        'nombre':'sergio',
        'seccion': '001V',
        'promedio': 5.5

    },
    {
        'codigo':'EST002',
        'nombre':'yessenia',
        'seccion': '001V',
        'promedio': 6.1
    }

]
# -------------------------------------------------------------------------PEDIR NUMERO
def pedir_numero(mensaje):
    while True:
        try:
            numero=int(input(mensaje))
            if numero>0:
                return numero
            else:
                print('Ingrese un numero mayor que 0')

        except ValueError:
            print('numero ingresado invalido except activado')
# -------------------------------------------------------------------------LISTAR ESTUDIANTES

def listar_estudiantes(lista_estudiantes):

    if len(lista_estudiantes) == 0:
        print('No hay estudiantes')
        return

    aprobados = 0
    reprobados= 0

    print('------------------Listar Estudiantes--------------------')
    for estudiante in lista_estudiantes:
        print('--------------')
        print(f'Codigo: {estudiante['codigo']}')
        print(f'Nombre: {estudiante['nombre']}')
        print(f'Seccion: {estudiante['seccion']}')
        print(f'Promedio: {estudiante['promedio']}')
        print('--------------')

        if estudiante['promedio']>= 4:
            aprobados=aprobados+1
        else:
            reprobados+=1
        
    print(f'Total estudiantes: {len(lista_estudiantes)}')
    print(f'Estudiantes aprobados: {aprobados}')
    print(f'Estudiantes reprobados: {reprobados}')
# --------------------------------------------------------------------------BUSCAR ESTUDIANTES

def buscar_estudiantes(lista_estudiantes):
    if len(lista_estudiantes) == 0:
        print('No hay estudiantes')
        return 
    encontrado=False
    try:
        buscar=input("Ingrese el codigo del estudiante que busca: ").upper().strip()

        for estudiante in range(len(lista_estudiantes)):
            if lista_estudiantes[estudiante]['codigo']==buscar:
                print('--------------')
                print(f'Encontrado!!!')
                print(f'Codigo: {lista_estudiantes[estudiante]['codigo']}')
                print(f'Nombre: {lista_estudiantes[estudiante]['nombre']}')
                print(f'Seccion: {lista_estudiantes[estudiante]['seccion']}')
                print(f'Promedio: {lista_estudiantes[estudiante]['promedio']}')
                print('--------------')
                encontrado=True
                break
        if encontrado == False:

            print('Alumno no encontrado')
        
    except ValueError:
        print('except activado')
# --------------------------------------------------------------------------AGREGAR  ESTUDIANTES recuerda hacerlo 1 por 1 las validaciones

def agregar_estudiante(lista_estudiantes):
    menu1=True
    menu2=True
    menu3=True
    menu4=True
    print('-------------AGREGAR A UN ESTUDIANTE---------------')

    while menu1:
        try:
            repetido=False
            codigo=input('Ingrese el codigo del estudiante ').upper().strip()

            while len(codigo) <5 or ' ' in codigo:
                print('debe ser mayor o igual que 5 caracteres y no contener espacios')
                codigo=input('Ingrese el codigo del estudiante ').upper().strip()

            
            for i in range(len(lista_estudiantes)):
                if lista_estudiantes[i]['codigo']==codigo:
                    repetido=True

            if repetido == True:
                print('El codigo ya se encuentra creado')

            if repetido == False:
                print('codigo valido')
                menu1=False
        except ValueError:
            print('except activado')

    while menu2:  
        try:
            nombre=input('Ingrese el no0mbre del estudiante ')

            if nombre == '':
                print('el nombre no puede estar vacio')
            else:
                print('nombre agregado correctamente')
                menu2=False

        except ValueError:
            print('axcept activado')

    while menu3:

        try:
            seccion=input('Ingrese la seccion del estudiante ').strip().upper()
            if seccion == '001V' or seccion == '002V' or seccion =='003V':
                print('seccion agregada correctamente')
                menu3=False
            else:
                print('Tiene que ser 001v o 002v o 003v')
        except ValueError:
            print('except activado')

    while menu4:

        try:
            promedio=float(input('ingrese el promedio del alumno '))
            if promedio >= 1 and promedio <= 7:
                print('promedio ingresado correctamente')
                menu4=False
            else:
                print('tiene que ser entre 1 y 7')
        except ValueError:
            print('except activado')

    nuevo_estudiante={
        'codigo':codigo,
        'nombre':nombre,
        'seccion': seccion,
        'promedio': promedio
    }

    lista_estudiantes.append(nuevo_estudiante)
    print('estudiante agregado correctamente')
    # -----------------------------------------------------------------AGREGAR ESTUDIANTE
def modificar_estudiante(lista_estudiantes):

    menu6=True
    menu1=True
    menu2=True
    menu3=True
    menu4=True

    if len(lista_estudiantes) == 0:
        print('No hay estudiantes')
        return 
    encontrado=False
    try:
        buscar=input("Ingrese el codigo del estudiante que busca: ").upper().strip()

        for estudiante in range(len(lista_estudiantes)):
            if lista_estudiantes[estudiante]['codigo']==buscar:
                print('--------------')
                print(f'Encontrado!!!')
                print(f'Codigo: {lista_estudiantes[estudiante]['codigo']}')
                print(f'Nombre: {lista_estudiantes[estudiante]['nombre']}')
                print(f'Seccion: {lista_estudiantes[estudiante]['seccion']}')
                print(f'Promedio: {lista_estudiantes[estudiante]['promedio']}')
                print('--------------')
                encontrado=True
                

                while menu6:

                    print("----------- MODIFICAR ESTUDIANTE---------------")
                    print("1.- Cambiar codigo")
                    print("2.- cambiar nombre")
                    print("3.- cambiar seccion")
                    print("4.- cambiar promedio")
                    print("5.- salir")

                    opcion=int(input('Ingrese una opcion'))

                    match opcion:

                        case 1:
                            while menu1:
                                try:
                                    repetido=False
                                    codigo=input('Ingrese el codigo del estudiante ').upper().strip()

                                    while len(codigo) <5 or ' ' in codigo:
                                        print('debe ser mayor o igual que 5 caracteres y no contener espacios')
                                        codigo=input('Ingrese el codigo del estudiante ').upper().strip()

                                    
                                    for i in range(len(lista_estudiantes)):
                                        if lista_estudiantes[i]['codigo']==codigo:
                                            repetido=True

                                    if repetido == True:
                                        print('El codigo ya se encuentra creado')

                                    if repetido == False:
                                        print('codigo valido')
                                        menu1=False
                                except ValueError:
                                    print('except activado')

                            lista_estudiantes[estudiante]['codigo']=codigo
                            print('cambio guardado')
                            menu6=False
                    
                        case 2:
                            while menu2:  
                                try:
                                    nombre=input('Ingrese el no0mbre del estudiante ')

                                    if nombre == '':
                                        print('el nombre no puede estar vacio')
                                    else:
                                        print('nombre agregado correctamente')
                                        menu2=False

                                except ValueError:
                                    print('axcept activado')

                            lista_estudiantes[estudiante]['nombre']=nombre
                            print('cambio guardado')
                            menu6=False
                        
                        case 3:
                            while menu3:
                                try:
                                    seccion=input('Ingrese la seccion del estudiante ').strip().upper()
                                    if seccion == '001V' or seccion == '002V' or seccion =='003V':
                                        print('seccion agregada correctamente')
                                        menu3=False
                                    else:
                                        print('Tiene que ser 001v o 002v o 003v')
                                except ValueError:
                                    print('except activado')
                            lista_estudiantes[estudiante]['seccion']=seccion
                            print('cambio guardado')
                            menu6=False
                        
                        case 4:
                            while menu4:

                                try:
                                    promedio=float(input('ingrese el promedio del alumno '))
                                    if promedio >= 1 and promedio <= 7:
                                        print('promedio ingresado correctamente')
                                        menu4=False
                                    else:
                                        print('tiene que ser entre 1 y 7')
                                except ValueError:
                                    print('except activado')

                            lista_estudiantes[estudiante]['promedio']=promedio
                            print('cambio guardado')
                            menu6=False

                        case 5:
                            menu6=False


        if encontrado == False:

            print('Alumno no encontrado')
        
    except ValueError:
        print('except activado')

# ----------------------------------------------------------------------------------------ELIMINAR ESTUDIANTE importante ponerle el brake si es que elimino algo

def eliminar_estudiante(lista_estudiantes):

    encontrado=False
    try:
        buscar=input("Ingrese el codigo del estudiante que busca: ").upper().strip()

        for estudiante in range(len(lista_estudiantes)):
            if lista_estudiantes[estudiante]['codigo']==buscar:
                print('--------------')
                print(f'Encontrado!!!')
                print(f'Codigo: {lista_estudiantes[estudiante]['codigo']}')
                print(f'Nombre: {lista_estudiantes[estudiante]['nombre']}')
                print(f'Seccion: {lista_estudiantes[estudiante]['seccion']}')
                print(f'Promedio: {lista_estudiantes[estudiante]['promedio']}')
                print('--------------')
                encontrado=True
                
                decision=input('Desea elimarlo??? S/N').upper().strip()

                if decision=='S':
                    lista_estudiantes.pop(estudiante)
                    print('elimidano')
                    break 
        if encontrado == False:

            print('Alumno no encontrado')
        
    except ValueError:
        print('except activado')
    
while menu:
    try:

        print("----------- CRUD ESTUDIANTES---------------")
        print("------------------ MENU--------------------")
        print("1.- Listar estudiantes")
        print("2.- Buscar estudiante")
        print("3.- Agregar estudiante")
        print("4.- Modificar estudiante")
        print("5.- Eliminar estudiante")
        print("6.- Salir")

        opcion=pedir_numero('Ingrese una opcion: ')

        match opcion:

            case 1:
                listar_estudiantes(estudiantes)

            case 2:
                buscar_estudiantes(estudiantes)

            case 3:
                agregar_estudiante(estudiantes)

            case 4:
                modificar_estudiante(estudiantes)

            case 5:
                eliminar_estudiante(estudiantes)

            case 6:

                print('adios')
                menu=False

    except ValueError:
        print('except activado')