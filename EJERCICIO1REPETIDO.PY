


estudiantes = [ 
    {
        'codigo':'EST001',
        'nombre':'SERGIO',
        'seccion':'001V',
        'promedio': 5.5
    },

    {
        'codigo':'EST002',
        'nombre':'YESSENIA',
        'seccion':'001V',
        'promedio': 6.1
    }

]

# ----------------------------------------------------------------------------1 LISTAR ESTUDIANTES

def listar_estudiantes(lista_estudiantes):

    if len(lista_estudiantes) == 0:

        print('No hay alumnos registrados')
        return
    
    for i in lista_estudiantes:
        print('------------------')
        print(f'codigo: {i['codigo']}')
        print(f'nombre: {i['nombre']}')
        print(f'seccion: {i['seccion']}')
        print(f'promedio: {i['promedio']}')
        print('------------------')
# ----------------------------------------------------------------------------2 BUSCAR ESTUDIANTES



def buscar_estudiantes(lista_estudiantes):

    print('--------BUSCAR ESTUDIANTE------------')

    codigo=pedir_texto('ingrese el codigo que desea buscar')

    buscar_por_codigo(lista_estudiantes, codigo)

# ----------------------------------------------------------------------------3 AGREGAR ESTUDIANTES

def agregar_estudiantes(lista_estudiantes):
    repetido=False
    menu1=True
    menu2=True
    menu3=True

    while menu1:

        codigo=pedir_texto('Ingrese el codigo de lestudiante')

        while len(codigo) < 5 or ' ' in codigo:
            print('El codigo debe ser mayor o igual a 5 caracteres y no contener espacios')
            codigo=pedir_texto('Ingrese el codigo de lestudiante')

        for i in range(len(lista_estudiantes)):
            if lista_estudiantes[i]['codigo']==codigo:
                repetido=True
                print('Estudiante repetido')
                
        if repetido ==False:
            print("Codigo ingresado con esxito")
            menu1=False

    while True:

        nombre=pedir_texto('ingrese el nombre del estudiante')

        if '' == nombre:
            print('el nombre no puede estar vacio')
        else:
            print('Nombre ingresado con exito')
            break

    while menu2:

        seccion=pedir_texto('Ingrese la seccion')

        if seccion == '001V' or seccion == '002V' or seccion == '003V':
            print("correcto")
            menu2=False
        else:
            print('incorrecta tu wea')
            
        

    while menu3:

        promedio=float(input('ingrese el promedio'))

        if promedio >= 1 and promedio <= 7:
            print('proemdio correcto')
            menu3=False
        else:
            print('promedio incorrecto')

    nuevo_estudiante={
        'codigo':codigo,
        'nombre':nombre,
        'seccion':seccion,
        'promedio': promedio
    }

    lista_estudiantes.append(nuevo_estudiante)
    print('estudiante agregado correctamente')
# ----------------------------------------------------------------------------4 MODIFICAR ESTUDIANTES

def modificar_estudiante(lista_estudiantes):
    menu=True
    menu1=True
    menu2=True
    menu3=True

    encontrado=False

    if len(lista_estudiantes) ==0:
        print('No hay estudiantes')
        return
    
    codigo=pedir_texto('Ingrese el codigo del estudiante que busca')

    for i in range(len(lista_estudiantes)):
        if lista_estudiantes[i]["codigo"] == codigo:
            print('encontrado')
            encontrado=True

    if encontrado==True:

        while menu:

            print('1-codigo')
            print('2-nombre')
            print('3-seccion')
            print('4-promedio')

            opcion=pedir_mayor_que_cero('ingrese una opcion')

            match opcion:

                case 1:
                    while menu1:
                        repetido=False

                        codigo=pedir_texto('Ingrese el codigo de lestudiante')

                        while len(codigo) < 5 or ' ' in codigo:
                            print('El codigo debe ser mayor o igual a 5 caracteres y no contener espacios')
                            codigo=pedir_texto('Ingrese el codigo de lestudiante')

                        for i in range(len(lista_estudiantes)):
                            if lista_estudiantes[i]['codigo']==codigo:
                                repetido=True
                                print('Estudiante repetido')
                                
                        if repetido ==False:
                            print("Codigo ingresado con esxito")
                            menu1=False

                    lista_estudiantes[i]['codigo']=codigo
                    print('codigo cambiado')
                    menu=False

                case 2:
                    while True:

                        nombre=pedir_texto('ingrese el nombre del estudiante')

                        if '' == nombre:
                            print('el nombre no puede estar vacio')
                        else:
                            print('Nombre ingresado con exito')
                            break

                    lista_estudiantes[i]['nombre']=nombre
                    menu=False
                case 3:

                    while menu2:

                        seccion=pedir_texto('Ingrese la seccion')

                        if seccion == '001V' or seccion == '002V' or seccion == '003V':
                            print("correcto")
                            menu2=False
                        else:
                            print('incorrecta tu wea')

                    lista_estudiantes[i]['seccion']=seccion
                    menu=False

                case 4:

                    while menu3:

                        promedio=float(input('ingrese el promedio'))

                        if promedio >= 1 and promedio <= 7:
                            print('proemdio correcto')
                            menu3=False
                        else:
                            print('promedio incorrecto')

                    lista_estudiantes[i]['promedio']=promedio
                    menu=False
                
    if encontrado==False:
        print('No encontrado')

# ----------------------------------------------------------------------------pedir texto

def eliminar_estudiante(lista_estudiantes):

    encontrado=False

    codigo=pedir_texto('ingrese el codigo del wn a eliminar')

    for i in range(len(lista_estudiantes)):
        if lista_estudiantes[i]['codigo']==codigo:
            encontrado=True
            print('encontrado')
        
        if encontrado == True:

            pregunta=pedir_texto('Quieres eliminarlo??? S/N')

            if pregunta == 'S':

                lista_estudiantes.pop(i)
                print('eliminado')
            
            else:

                print('no borrado')



        if encontrado == False:
            print('no encontrado')


# ----------------------------------------------------------------------------BUSCAR POR CODIGO de nuevo me equivoque 
# poniendole la forma de arriba "la de listar estudiantes con su for i in lista_estudiantes"

def buscar_por_codigo(lista_estudiantes, codigo):

    encontrado=False

    for i in range(len(lista_estudiantes)):
        if lista_estudiantes[i]['codigo'] == codigo:
            print ('encontrado')
            print('------------------')
            print(f'codigo: {lista_estudiantes[i]['codigo']}')
            print(f'nombre: {lista_estudiantes[i]['nombre']}')
            print(f'seccion:  {lista_estudiantes[i]['seccion']}')
            print(f'promedio:  {lista_estudiantes[i]['promedio']}')
            print('------------------')
            encontrado=True
            break

    if encontrado==False:

        print('estudiante no encontrado')

# ----------------------------------------------------------------------------pedir texto

def pedir_texto(mensaje):

    texto=input(mensaje).upper().strip()
    return texto

# ----------------------------------------------------------------------------PEDIR ENTERO

def pedir_numero(mensaje):

    while True:

        try:
            numero=int(input(mensaje))
            return numero

        except ValueError:
            print('except activado')

# ----------------------------------------------------------------------------PEDIR ENTERO

def pedir_mayor_que_cero (mensaje):

    while True:

        try:
            entero=int(input(mensaje))
            if entero >0:
                return entero
            else:
                print('tiene que ser mayor que 0')

        except ValueError:
            print('except activado')


# ----------------------------------------------------------------------------MENU
def ejecutar ():

    menu=True

    while menu:

        print("----------- CRUD ESTUDIANTES---------------")
        print("------------------ MENU--------------------")
        print("1.- Listar estudiantes")
        print("2.- Buscar estudiante")
        print("3.- Agregar estudiante")
        print("4.- Modificar estudiante")
        print("5.- Eliminar estudiante")
        print("6.- Salir")

        opcion= pedir_mayor_que_cero('Ingrese una opcion: ')
        
        match opcion:

            case 1:

                listar_estudiantes(estudiantes)
            
            case 2:
                buscar_estudiantes(estudiantes)

            case 3:
                agregar_estudiantes(estudiantes)

            case 4:
                modificar_estudiante(estudiantes)

            case 5:
                eliminar_estudiante(estudiantes)

            case 6:

                print("adios")
                menu=False

ejecutar()