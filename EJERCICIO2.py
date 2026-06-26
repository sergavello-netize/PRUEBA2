# =============================================================================
# Nombre del archivo: apellido_nombre_ejercicio2.py
# Ejercicio 2: Sistema CRUD de biblioteca
# =============================================================================

# Lista principal para almacenar los registros de libros
libros = [
    {
        'codigo': 'LIB01',
        'titulo': 'EL QUIJOTE',
        'autor': 'MIGUEL DE CERVANTES',
        'stock': 5,
        'prestados': 2
    },
    {
        'codigo': 'LIB02',
        'titulo': 'CIEN ANOS DE SOLEDAD',
        'autor': 'GABRIEL GARCIA MARQUEZ',
        'stock': 3,
        'prestados': 0
    }
]

# =============================================================================
# 1. FUNCIONES DE VALIDACIÓN Y UTILIDADES
# =============================================================================

def mostrar_menu():
    """Muestra las opciones disponibles en la consola."""
    print("\n================ MENU BIBLIOTECA ================")
    print("1. Listar libros")
    print("2. Buscar libro")
    print("3. Agregar libro")
    print("4. Modificar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("=================================================")

def pedir_entero_mayor_o_igual_cero(mensaje):
    """Solicita un número entero por teclado controlando ValueError y rangos."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Error: El valor debe ser mayor o igual a 0.")
        except ValueError:
            print("Error: Ingrese un número entero válido.")

def pedir_texto(mensaje):
    """Solicita un texto asegurando que no esté vacío y estandariza a mayúsculas."""
    while True:
        texto = input(mensaje).strip().upper()
        if texto != "":
            return texto
        print("Error: Este campo no puede estar vacío.")

def pedir_codigo_nuevo(lista_libros):
    """Valida que el código sea de mínimo 4 caracteres, sin espacios y único."""
    while True:
        codigo = input("Ingrese el código del libro: ").strip().upper()
        
        # Validar largo y espacios
        if len(codigo) < 4 or " " in codigo:
            print("Error: El código debe tener mínimo 4 caracteres y no contener espacios.")
            continue
            
        # Validar unicidad usando la función de búsqueda requerida
        if buscar_indice_por_codigo(lista_libros, codigo) != -1:
            print("Error: Este código ya está registrado. Ingrese uno único.")
            continue
            
        return codigo

def calcular_disponibles(libro):
    """Retorna la disponibilidad restando prestados al stock total."""
    return libro['stock'] - libro['prestados']

# =============================================================================
# 2. FUNCIÓN DE BÚSQUEDA REQUERIDA
# =============================================================================

def buscar_indice_por_codigo(lista, codigo):
    """Busca un registro por código y retorna su posición o -1 si no existe."""
    for i in range(len(lista)):
        if lista[i]['codigo'] == codigo:
            return i
    return -1

# =============================================================================
# 3. FUNCIONES OPERACIONES CRUD
# =============================================================================

def listar_libros(lista_libros):
    """Muestra todos los libros y añade el desafío de filtrar disponibilidad."""
    if len(lista_libros) == 0:
        print("No hay libros registrados en la biblioteca.")
        return

    print("\n--- Opciones de listado ---")
    print("1. Listar todos los libros")
    print("2. Listar solo libros con disponibilidad mayor que 0 (Desafío)")
    opcion_lista = input("Seleccione una opción: ").strip()

    print("\n-------------------------- LISTA DE LIBROS --------------------------")
    for libro in lista_libros:
        disponibles = calcular_disponibles(libro)
        
        # Si eligió la opción 2 del desafío, se salta los que no tienen disponibles
        if opcion_lista == "2" and disponibles <= 0:
            continue

        print(f"Código: {libro['codigo']}")
        print(f"Título: {libro['titulo']}")
        print(f"Autor:  {libro['autor']}")
        print(f"Stock Total: {libro['stock']} | Prestados: {libro['prestados']} | Disponibles: {disponibles}")
        print("---------------------------------------------------------------------")

def buscar_libro(lista_libros):
    """Busca un libro por su código e imprime toda su información."""
    if len(lista_libros) == 0:
        print("No hay libros registrados.")
        return

    codigo_buscar = input("Ingrese el código del libro a buscar: ").strip().upper()
    indice = buscar_indice_por_codigo(lista_libros, codigo_buscar)

    if indice != -1:
        libro = lista_libros[indice]
        print("\n---------------- Libro Encontrado ----------------")
        print(f"Código: {libro['codigo']}")
        print(f"Título: {libro['titulo']}")
        print(f"Autor:  {libro['autor']}")
        print(f"Stock Total: {libro['stock']}")
        print(f"Prestados:   {libro['prestados']}")
        print(f"Disponibles: {calcular_disponibles(libro)}")
        print("--------------------------------------------------")
    else:
        print("Error: Libro no encontrado.")

def agregar_libro(lista_libros):
    """Registra un nuevo libro aplicando todas las validaciones."""
    print("\n--------------- REGISTRAR NUEVO LIBRO ---------------")
    
    codigo = pedir_codigo_nuevo(lista_libros)
    titulo = pedir_texto("Ingrese el título del libro: ")
    autor = pedir_texto("Ingrese el autor del libro: ")
    stock = pedir_enteros_inventario("Ingrese el stock total: ", tipo="stock", libro_actual=None)
    prestados = pedir_enteros_inventario("Ingrese la cantidad de libros prestados: ", tipo="prestados", libro_actual={'stock': stock})

    nuevo = {
        'codigo': codigo,
        'titulo': titulo,
        'autor': autor,
        'stock': stock,
        'prestados': prestados
    }
    
    lista_libros.append(nuevo)
    print("¡Libro agregado correctamente!")

def pedir_enteros_inventario(mensaje, tipo, libro_actual=None):
    """Auxiliar para asegurar la regla de negocio: prestados <= stock."""
    while True:
        valor = pedir_entero_mayor_o_igual_cero(mensaje)
        if tipo == "prestados":
            limite_stock = libro_actual['stock']
            if valor <= limite_stock:
                return valor
            print(f"Error: Los prestados ({valor}) no pueden superar al stock total ({limite_stock}).")
        else:
            # Si estamos editando stock, el nuevo stock no puede ser menor a los ya prestados
            if libro_actual and valor < libro_actual['prestados']:
                print(f"Error: El stock no puede ser menor a los libros actualmente prestados ({libro_actual['prestados']}).")
                continue
            return valor

def modificar_libro(lista_libros):
    """Permite alterar campos específicos usando submenú interno asegurando índices."""
    if len(lista_libros) == 0:
        print("No hay libros registrados.")
        return

    codigo_buscar = input("Ingrese el código del libro a modificar: ").strip().upper()
    indice = buscar_indice_por_codigo(lista_libros, codigo_buscar)

    if indice == -1:
        print("Error: Libro no encontrado.")
        return

    libro = lista_libros[indice]
    print(f"\nLibro Seleccionado: {libro['titulo']}")
    
    menu_modificar = True
    while menu_modificar:
        print("\n--- Campos Disponibles ---")
        print("1. Modificar Título")
        print("2. Modificar Autor")
        print("3. Modificar Stock")
        print("4. Modificar Cantidad Prestada")
        print("5. Volver al menú principal")
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 1:
                libro['titulo'] = pedir_texto("Ingrese el nuevo título: ")
                print("Título actualizado con éxito.")
            elif opcion == 2:
                libro['autor'] = pedir_texto("Ingrese el nuevo autor: ")
                print("Autor actualizado con éxito.")
            elif opcion == 3:
                libro['stock'] = pedir_enteros_inventario("Ingrese el nuevo stock total: ", tipo="stock", libro_actual=libro)
                print("Stock actualizado con éxito.")
            elif opcion == 4:
                libro['prestados'] = pedir_enteros_inventario("Ingrese la nueva cantidad de prestados: ", tipo="prestados", libro_actual=libro)
                print("Cantidad prestada actualizada con éxito.")
            elif opcion == 5:
                print("Guardando cambios y volviendo...")
                menu_modificar = False
            else:
                print("Error: Opción inválida.")
        except ValueError:
            print("Error: Ingrese un número válido de opción.")

def eliminar_libro(lista_libros):
    """Busca el libro por código, pide confirmación y lo elimina con seguridad."""
    if len(lista_libros) == 0:
        print("No hay libros registrados.")
        return

    codigo_buscar = input("Ingrese el código del libro a eliminar: ").strip().upper()
    indice = buscar_indice_por_codigo(lista_libros, codigo_buscar)

    if indice == -1:
        print("Error: Libro no encontrado.")
        return

    libro = lista_libros[indice]
    print(f"\nLibro encontrado: {libro['titulo']} - Autor: {libro['autor']}")
    
    # Validación obligatoria: Confirmación previa antes de eliminar
    confirmacion = pedir_texto("¿Está seguro que desea eliminar este libro de forma permanente? (SI/NO): ")
    
    if confirmacion == "SI":
        lista_libros.pop(indice)
        print("¡El libro ha sido eliminado de la biblioteca!")
    else:
        print("Operación cancelada. El libro no fue borrado.")

def ejecutar_programa():
    """Controla el ciclo global y las llamadas según la opción del menú."""
    programa_activo = True
    
    while programa_activo:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción de operación: "))
            
            if opcion == 1:
                listar_libros(libros)  # <--- CORREGIDO: Llamada limpia a la función
            elif opcion == 2:
                buscar_libro(libros)
            elif opcion == 3:
                agregar_libro(libros)
            elif opcion == 4:
                modificar_libro(libros)
            elif opcion == 5:
                eliminar_libro(libros)
            elif opcion == 6:
                print("\n¡Gracias por utilizar el Sistema de Biblioteca! Saliendo...")
                programa_activo = False
            else:
                print("Error: Opción fuera de rango (1-6).")
        except ValueError:
            print("Error crítico: Debe ingresar un valor de opción numérico.")

ejecutar_programa()