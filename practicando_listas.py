menu=True
mis_frutas = ['manzanas', 'platanos', 'naranjas']
IDs = [101, 102, 103]
cantidades=[10, 15, 7]

for x, y, z in zip(mis_frutas, IDs, cantidades):

    print(f'ID: {y} = {z} {x}')

print('--------------------------------------------------------------------------------')

for i in range(len(mis_frutas)):
    print(f'ID: {IDs[i]} = {cantidades[i]} {mis_frutas[i]}')

    # -------------------------------------------------------------------------------------------------------------

    # BUSCAR ALGUNA WEA

# while True:

#     try:

#         IDbuscado= int(input('Ingrese el id del elemento que busca'))

#         if IDbuscado in IDs:

#             x = IDs.index(IDbuscado)
#             print(f'ENCONTRADO!!!  ID: {IDs[x]} = {cantidades[x]} {mis_frutas[x]}')
#             break

#         else:

#             print('ID no encontrado')

#     except ValueError:

#         print('lo sentimos valor ingresado invalido')

# -------------------------------------------------------------------------------------------------------------

# AGREGAR NUEVA FRUTAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

# while True:

#     try:

#         id=max(IDs)+1
#         agregarFruta = input('Indique el nombre de la fruta a agregar')
#         agregarCantidad=int(input('Indique la cantidad de frutas que hay'))
#         mis_frutas.append(agregarFruta)
#         cantidades.append(agregarCantidad)
#         IDs.append(id)
#         break

#     except ValueError:

#         print('except activado ')

# for x, y, z in zip (mis_frutas, IDs, cantidades):

#     print(f'ID: {y} = {z} {x}')

# -----------------------------------------------------------------------------------------------------------

# AGREGAR SUMANDOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO

# while menu:

#     try:

#         buscarID= int(input('Ingrese el id de la fruta que desea abastecer'))

#         if buscarID in IDs:

#             posicion = IDs.index(buscarID)

#             agregar=int(input('indique la cantidad de frutas a agregar'))

#             cantidades[posicion] = cantidades[posicion] + agregar

#             print(f'se han agregado {agregar} {mis_frutas[posicion]}')
#             print(f'ID: {IDs[posicion]} = {cantidades[posicion]} {mis_frutas[posicion]}')
#             menu=False

#         else:

#             print('id no encontrado')

#     except ValueError:

#         print('except activado')

# -----------------------------------------------------------------------------------------------------

# ELIMAR

buscarID=int(input('Ingrese el id que desea eliminar'))

if buscarID in IDs:

    posicion = IDs.index(buscarID)
    mis_frutas.pop(posicion)
    IDs.pop(posicion)
    cantidades.pop(posicion)

    for i in range(len(mis_frutas)):

        print(f'id : {IDs[i]} = {cantidades[i]} {mis_frutas[i]}')
