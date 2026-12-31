#LISTA PRINCIPAL
estudiantes = []

#------FUNCIONES------
def agregar_estudiante():
    try:
        id_est = int(input("\nIngrese ID: "))

        #VALIDAR QUE EL ID SEA UNICO
        for est in estudiantes: #Se usa for porque hay subdiccionarios y un if no evalúa sus claves, solo los subdiccionarios completos
            if est["id"] == id_est:
                print("\n\tError: el ID ya existe")
                return
            
        nombre = input("Ingrese el nombre: ")
        nota = float(input("Ingrese la nota: "))

        #VALIDAR QUE LA NOTA SEA MAYOR A 0 Y MENOR A 101
        if nota < 0 or nota > 100:
            print("\nNota inválida... por favor de 0 a 100")
            return

        estudiantes.append({ #append no funciona con diccionarios, pero sí con listas que tienen subdiccionarios
            "id": id_est,
            "nombre": nombre,
            "nota": nota
        })
        print("\nEstudiante agregado correctamente")

    except:
        print("\nError en los datos ingresados")

def mostrar_estudiantes():
    if len(estudiantes) == 0:
        print("\nNo hay estudiantes ingresados")

    else:
        print("\n\tLISTA DE ESTUDIANTES")
        for est in estudiantes: #est es cada subdiccionario, los [] son para mostrar los valores de cierta clave
            print(f"ID: {est['id']} | Nombre: {est['nombre']} |  Nota: {est['nota']}")

def buscar_estudiante():
    if len(estudiantes) == 0:
        print("\nNo hay estudiantes ingresados")
    else:
        try:
            id_buscar = int(input("\nIngrese el ID a buscar: "))
            encontrado = False

            for est in estudiantes: 
                if est['id'] == id_buscar: 
                    print(f"\nEncontrado: \nNombre: {est['nombre']} | Nota: {est['nota']}")
                    encontrado = True
                    break

            if not encontrado:
                print("\nNo se encontró el estudiante")
        
        except:
            print("\nError: ID inválido")

def eliminar_estudiante():
    if len(estudiantes) == 0:
        print("\nNo hay estudiantes ingresados")
    else:
        try:
            id_eliminar = int(input("\nIngrese ID a eliminar: "))
            eliminado = False

            for est in estudiantes:
                if est['id'] == id_eliminar:
                    estudiantes.remove(est)
                    eliminado = True
                    print("\nEstudiante eliminado")
                    break
            
            if not eliminado:
                print("\nEstudiante no encontrado")

        except:
            print("\nError: ID inválido")

def mostrar_promedio():
    if len(estudiantes) == 0:
        print("\nNo hay estudiantes ingresados")
    else:
        sumatoria = 0

        print(f"\n\tNOTAS DE {len(estudiantes)} ESTUDIANTES")
        for est in estudiantes:
            print(f"Estudiante: {est['nombre']} | Nota: {est['nota']}")

        for est in estudiantes:
            sumatoria += est['nota']

        promedio = sumatoria / len(estudiantes)

        print(f"\nLa suma de los {len(estudiantes)} estudiantes es: {sumatoria}")
        print(f"El promedio de todas las notas es: {promedio}")
        

#------PROGRAMA PRINCIPAL (MENU)------
while True:
    print("\n\t---SISTEMA DE ESTUDIANTES---")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Eliminar estudiante")
    print("5. Mostrar promedio general")
    print("6. Salir")

    try:
        opcion = int(input("\nSeleccione una opción: "))

        if opcion == 1:
            agregar_estudiante()

        elif opcion == 2:
            mostrar_estudiantes()

        elif opcion == 3:
            buscar_estudiante()

        elif opcion == 4:
            eliminar_estudiante()

        elif opcion == 5:
            mostrar_promedio()

        elif opcion == 6:
            print("\nSaliendo del sistema...")
            break

        else:
            print("\nOpción inválida")

    except:
        print("\nError: Ingrese un número válido")