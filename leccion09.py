with open("tareas.txt", "w", encoding="utf-8") as archivo:
    for i in range(3):
        tarea = input(f"Tarea {i + 1}: ")
        archivo.write(tarea + "\n")

print("\nMis tareas:")
with open("tareas.txt", "r", encoding="utf-8") as archivo:
    for i, linea in enumerate(archivo, start=1):
        print(f"{i}. {linea.strip()}")