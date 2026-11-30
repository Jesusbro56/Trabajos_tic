# PROYECTO PARCIAL 2: SISTEMA DE GESTIÓN DE ALUMNOS

# Lista donde se guardan los alumnos
alumnos = []

# REQUISITO: Menú principal
while True:
    print("\n===== SISTEMA DE ALUMNOS =====")
    print("1. Agregar alumno")
    print("2. Consultar alumnos")
    print("3. Buscar alumno")
    print("4. Modificar calificación")
    print("5. Eliminar alumno")
    print("6. Contar alumnos")
    print("7. Ordenar alumnos por calificación")
    print("8. Salir")

    opcion = input("Elige una opción: ")

    # REQUISITO: Agregar registros
    if opcion == "1":
        nombre = input("Escribe el nombre del alumno: ")
        calificacion = float(input("Escribe la calificación: "))

        alumno = {
            "nombre": nombre,
            "calificacion": calificacion
        }

        alumnos.append(alumno)
        print("Alumno agregado correctamente.")

    # REQUISITO: Consultar registros
    elif opcion == "2":
        print("\n--- ALUMNOS REGISTRADOS ---")

        if len(alumnos) == 0:
            print("No hay alumnos registrados.")
        else:
            for alumno in alumnos:
                print(alumno["nombre"], "-", alumno["calificacion"])

    # REQUISITO: Buscar registros
    elif opcion == "3":
        nombre = input("Escribe el nombre del alumno a buscar: ")
        encontrado = False

        for alumno in alumnos:
            if alumno["nombre"].lower() == nombre.lower():
                print("Alumno encontrado:")
                print(alumno["nombre"], "-", alumno["calificacion"])
                encontrado = True

        if encontrado == False:
            print("No se encontró ese alumno.")

    # REQUISITO: Modificar registros
    elif opcion == "4":
        nombre = input("Escribe el nombre del alumno a modificar: ")
        encontrado = False

        for alumno in alumnos:
            if alumno["nombre"].lower() == nombre.lower():
                nueva_calificacion = float(input("Escribe la nueva calificación: "))
                alumno["calificacion"] = nueva_calificacion
                print("Calificación modificada.")
                encontrado = True

        if encontrado == False:
            print("No se encontró ese alumno.")

    # REQUISITO: Eliminar registros
    elif opcion == "5":
        nombre = input("Escribe el nombre del alumno a eliminar: ")
        encontrado = False

        for alumno in alumnos:
            if alumno["nombre"].lower() == nombre.lower():
                alumnos.remove(alumno)
                print("Alumno eliminado.")
                encontrado = True
                break

        if encontrado == False:
            print("No se encontró ese alumno.")

    # REQUISITO: Contar registros
    elif opcion == "6":
        print("Total de alumnos:", len(alumnos))

    # REQUISITO: Ordenar información
    elif opcion == "7":
        alumnos_ordenados = sorted(alumnos, key=lambda alumno: alumno["calificacion"], reverse=True)

        print("\n--- ALUMNOS ORDENADOS POR CALIFICACIÓN ---")
        for alumno in alumnos_ordenados:
            print(alumno["nombre"], "-", alumno["calificacion"])

    # REQUISITO: Salir del sistema
    elif opcion == "8":
        print("Gracias por usar el sistema.")
        break

    else:
        print("Opción no válida.")
