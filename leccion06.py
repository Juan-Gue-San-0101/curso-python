agenda = {}

while True:
    print("\n--- Agenda ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Ver todos")
    print("4. Salir")

    opcion = input("Elige una opción (1-4): ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        agenda[nombre] = telefono
        print("Contacto guardado.")

    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        if nombre in agenda:
            print(f"Teléfono: {agenda[nombre]}")
        else:
            print("No encontrado.")

    elif opcion == "3":
        if agenda:
            for nombre, telefono in agenda.items():
                print(f"{nombre}: {telefono}")
        else:
            print("La agenda está vacía.")

    elif opcion == "4":
        print("Adiós.")
        break

    else:
        print("Opción no válida.")
