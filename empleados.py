import os

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

empleados = []

while True:
    print("\n=== SISTEMA DE EMPLEADOS ===")
    print("1. Agregar empleado")
    print("2. Mostrar empleados")
    print("3. Buscar empleado por ID")
    print("4. Eliminar empleado por ID")
    print("5. Salir")

    try:
        opcion = int(input("Seleccione una opción: "))
        limpiar_pantalla()

        # AGREGAR EMPLEADO
        if opcion == 1:
            try:
                id_emp = int(input("\nIngrese ID: "))

                #Validar que el ID no exista
                existe = False
                for emp in empleados:
                    if emp["id"] == id_emp:
                        existe = True
                        break

                if existe:
                    print("\n\tError: el ID ya existe")
                else:
                    nombre = input("Ingrese nombre: ")
                    salario = float(input("Ingrese salario: "))

                    empleados.append({
                        "id": id_emp,
                        "nombre": nombre,
                        "salario": salario
                    })

                    print("\n\tEmpleado agregado correctamente")

            except:
                print("\n\tError en los datos ingresados")

        # MOSTRAR EMPLEADOS
        elif opcion == 2:
            if len(empleados) == 0:
                print("\n\tNo hay empleados registrados")
            else:
                print("\n\tLista de empleados:")
                for emp in empleados:
                    print(f"ID: {emp['id']} | Nombre: {emp['nombre']} | Salario: Q{emp['salario']}")

        # BUSCAR EMPLEADO
        elif opcion == 3:
            try:
                id_buscar = int(input("\nIngrese ID a buscar: "))
                encontrado = False

                for emp in empleados:
                    if emp["id"] == id_buscar:
                        print(f"Empleado encontrado: {emp['nombre']} - Q{emp['salario']}")
                        encontrado = True
                        break
                
                if not encontrado:
                    print("\n\tEmpleado no encontrado")
        
            except:
                print("\n\tError: ID inválido")
        
        # ELIMINAR EMPLEADO
        elif opcion == 4:
            try:
                id_eliminar = int(input("Ingrese ID a eliminar: "))
                eliminado = False

                for emp in empleados:
                    if emp["id"] == id_eliminar:
                        empleados.remove(emp)
                        eliminado = True
                        print("\n\tEmpleado eliminado")
                        break
                
                if not eliminado:
                    print("\n\tEmpleado no encontrado")

            except:
                print("\n\tError: ID inválido")

        # SALIR
        elif opcion == 5:
            print("\n\tSaliendo del sistema...")
            break
        
        else:
            print("\n\tOpción inválida")

    except:
        limpiar_pantalla()
        print("\n\tError: Debe ingresar un número")
