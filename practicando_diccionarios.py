alumnos = {
    'id':101,
    'nombre':'sergio',
    'edad': 29,
    'notas': [3, 6, 6.5, 7]
}

print (alumnos.get('nombre', 'no encontrado'))

print("DATOS ALUMNOS")
print(f'Nombre: {alumnos.get('nombre')}')
print(f'Edad: {alumnos.get('edad')}')

for i in alumnos.get('notas'):

    print(i)

print(alumnos.get('notas')[0])

alumnos['asistencia']=80

print(alumnos)

alumnos.pop('asistencia')

print(alumnos)

for llave, valor in alumnos.items():

    print(f'{llave}:{valor}')