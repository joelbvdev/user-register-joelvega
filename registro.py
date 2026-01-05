# MENU REGISTRO

def menu_registro():
    print('\nRegistro de Usuarios.')
    print('1. Registrar Usuario.')
    print('2. Mostrar Usuarios.')
    print('3. Eliminar Usuario.')
    print('4. Editar Usuario.')
    print('5. Salir.')

# GUARDAR 

def guardar_usuario(nombre, edad):
    archivo = open("usuarios.csv", "a") # open abre el archivo ("a" funciona como append)
    archivo.write(nombre + ',' + edad + "\n") # write escribe el texto
    archivo.close() # close cierra el archivo y guarda

# CARGAR

def cargar_usuarios():
    usuarios = []

    try: # try intenta abrir 
        archivo = open("usuarios.csv", "r") # abre el archivo y "r" lo lee
        for linea in archivo:
            linea = linea.strip()
            datos = linea.split(',')
            usuarios.append(datos)
        archivo.close()
    except:
        pass

    return usuarios

# BORRAR USUARIOS POR COMPLETO

def borrar_completo_editar(usuarios):
    archivo = open('usuarios.csv', 'w')
    for usuario in usuarios:
        archivo.write(usuario[0] + ',' + usuario[1] + '\n')
    archivo.close()

# REGISTRO

def registro():
    usuarios = cargar_usuarios() # lo que hay en el archivo pasa a la lista

    while True:
        menu_registro()

        opcion = int(input('Seleccione una opcion: \n'))

        if opcion == 1:
            nombre = input('Usuario: ')
            edad = input('Edad: ')

            usuarios.append([nombre, edad]) # a la lista
            guardar_usuario(nombre, edad) # al archivo

            print('Usuario Registrado Correctamente.\n')

        elif opcion == 2:
            print('Lista de Usuarios.\n')
            for usuario in usuarios:
                print('Nombre: ', usuario[0], '- Edad: ', usuario[1])
        
        elif opcion == 3:
            print('\nLista de Usuarios.')
            for i in range(len(usuarios)):
                print(i + 1, '-', usuarios[i])
            
            eliminar = int(input('Seleccione el numero del usuario a eliminar: '))

            if eliminar >= 1 and eliminar <= len(usuario):
                usuarios.pop(eliminar - 1)
                borrar_completo_editar(usuarios)
                print('Usuario Eliminado.\n')
            else:
                print('Numero Invalido.')
        
        elif opcion == 4:
            print('\nLista de Usuarios.')
            for i in range(len(usuarios)):
                print(i + 1, '-', usuarios[i])

            editar = int(input('Seleccione el usuario a editar: '))

            if editar >= 1 and editar <= len(usuarios):
                nuevo_nombre = input('Nuevo Nombre: ')
                nueva_edad = input('Nueva Edad: ')

                usuarios[editar - 1] = 'Nombre: ' + nuevo_nombre + '- Edad: ' + nueva_edad
                borrar_completo_editar(usuarios)
 
        elif opcion == 5:
            print('Registro Cerrado.\n')
            break
    else:
        print('Opcion Invalida.')

registro()