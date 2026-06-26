#CRUD ESTUDIANTES
estudiantes = [
    {
        "codigo":"EST001"
        ,"nombre":"ANA PEREZ"
        ,"seccion":"001V"
        ,"promedio":5.8
    }
    , {
        "codigo":"EST002"
        ,"nombre":"LUIS GONZALEZ"
        ,"seccion":"002V"
        ,"promedio":3.7
    }
]

#función menú
def mostrar_menu():
    print("----------- CRUD ESTUDIANTES---------------")
    print("------------------ MENU--------------------")
    print("1.- Listar estudiantes")
    print("2.- Buscar estudiante")
    print("3.- Agregar estudiante")
    print("4.- Modificar estudiante")
    print("5.- Eliminar estudiante")
    print("6.- Salir")

def pedir_entero(mensaje):
    while True:
        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("Error: debe ingresar un número entero")

def pedir_promedio():
    while True:
        try:
            promedio = float(input("Ingrese promedio del estudiante: "))
            if promedio < 1 or promedio > 7:
                print("Error: el promedio debe estar entre 1 y 7")
            else:
                return promedio
        except ValueError:
            print("Error: debe ingresar un número válido para el promedio")

def pedir_texto_no_vacio(mensaje):
    while True:
        texto = input(mensaje).strip().upper()
        if texto == "":
            print("Error: el dato no puede ir vacío")
        else:
            return texto

def pedir_seccion():
    while True:
        seccion = input("Ingrese sección (001V, 002V o 003V)").strip().upper()
        if seccion == "001V" or seccion == "002V" or seccion == "003V":
            return seccion
        else:
            print("Error: la sección debe ser 001V, 002V o 003V.")

def determinar_estado(promedio):
    if promedio >= 4:
        return "APROBADO"
    else:
        return "REPROBADO"
    
#funcion para encontrar indice por código
def buscar_indice_por_codigo(lista_estudiantes ,codigo_buscado):
    for i in range(len(lista_estudiantes)): #recorre lista
        if lista_estudiantes[i]["codigo"] == codigo_buscado: #si codigo encontrado
            return i #devuelve posición o indice
    #si termina el for sin encontrar nada retorna -1
    return -1


def mostrar_datos_estudiante(estudiante):
    print(f"Código: {estudiante["codigo"]}")
    print(f"Nombre: {estudiante["nombre"]}")
    print(f"Sección: {estudiante["seccion"]}")
    print(f"Promedio: {estudiante["promedio"]}")
    print(f"Estado: {determinar_estado(estudiante["promedio"])}")

def listar_estudiantes(lista_estudiantes):
    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    
    print("---------------LISTADO DE ESTUDIANTES-----------------")
    aprobados = 0
    reprobados = 0
    for estudiante in lista_estudiantes:
        print("---------------------------------------")
        mostrar_datos_estudiante(estudiante)
        if estudiante["promedio"] >= 4:
            aprobados += 1
        else:
            reprobados +=1
    print("------------------------------------------------------")
    print(f"Total estudiantes: {len(lista_estudiantes)}")
    print(f"Aprobados: {aprobados}")
    print(f"Reprobados: {reprobados}")

def buscar_estudiante(lista_estudiantes):
    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    codigo = input("Ingrese codigo a buscar: ").strip().upper()
    posicion = buscar_indice_por_codigo(lista_estudiantes,codigo)
    if posicion == -1:
        print("No existe el estudiante")
    else:
        print("Estudiante encontrado")
        mostrar_datos_estudiante(lista_estudiantes[posicion])

def agregar_estudiante(lista_estudiantes):
    while True:
        codigo = input("Ingrese codigo del estudiante: ").strip().upper()

        if len(codigo)<5:
            print("Error: el codigo debe tener al menos 5 caracteres.")
            continue
        if " " in codigo:
            print("Error: el codigo no puede tener espacios en blanco.")
            continue
        posicion = buscar_indice_por_codigo(lista_estudiantes, codigo)

        if posicion != -1:
            print("Error: ya existe el estudiante.")
        else:
            break
    
    nombre = pedir_texto_no_vacio("Ingrese el nombre")
    seccion = pedir_seccion()
    promedio = pedir_promedio()

    nuevo_estudiente = {
        "codigo": codigo
        ,"nombre": nombre
        ,"seccion":seccion
        ,"promedio":promedio
    }

    lista_estudiantes.append(nuevo_estudiente)
    print("Estudiante agregado correctamente")

def modificar_estudiante(lista_estudiantes):
    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    codigo = input("Ingrese códgo estudiante").strip().upper()
    posicion = buscar_indice_por_codigo(lista_estudiantes, codigo)

    if posicion == -1:
        print("El estudiante no existe")
        return
    estudiante = lista_estudiantes[posicion]
    print("Estudiante seleccionado")
    mostrar_datos_estudiante(estudiante)

    print("Seleccione dato a modificar")
    print("1.- nombre")
    print("2.- sección")
    print("3.- promedio")
    print("4.- todo")

    opcion = pedir_entero("Ingrese la opción")
    match opcion:
        case 1:
            estudiante["nombre"] = pedir_texto_no_vacio("Ingrese nombre")
            print("Nombre modificado")
        case 2:
            estudiante["seccion"] = pedir_seccion()
            print("Seccion modificada")
        case 3:
            estudiante["promedio"] = pedir_promedio()
            print("Promedio modificado")
        case 4:
            estudiante["nombre"] = pedir_texto_no_vacio("Ingrese nombre")
            estudiante["seccion"] = pedir_seccion()
            estudiante["promedio"] = pedir_promedio()
            print("Datos modificados")
        case _:
            print("opción incorrecta")

def eliminar_estudiante(lista_estudiantes):
    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    codigo = input("Ingrese códgo estudiante").strip().upper()
    posicion = buscar_indice_por_codigo(lista_estudiantes, codigo)

    if posicion == -1:
        print("El estudiante no existe")
        return
    estudiante = lista_estudiantes[posicion]
    print("Estudiante seleccionado")
    mostrar_datos_estudiante(estudiante)

    confirmacion = input("Desea eliminar el estudiante? (S/N)").strip().upper()

    if confirmacion=="S":
        lista_estudiantes.pop(posicion)
        print("Estudiante eliminado")
    else:
        print("Eliminación cancelada")

def principal():
    menu_activo = True
    while menu_activo:
        mostrar_menu()
        opcion = pedir_entero("Ingrese la opción")
        match opcion:
            case 1:
                listar_estudiantes(estudiantes)
            case 2:
                buscar_estudiante(estudiantes)
            case 3:
                agregar_estudiante(estudiantes)
            case 4:
                modificar_estudiante(estudiantes)
            case 5: 
                eliminar_estudiante(estudiantes)
            case 6:
                print("Gracias por usar registro de estudiantes")
                menu_activo=False
            case _:
                print("Opción incorrecta")

principal()