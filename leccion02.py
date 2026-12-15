nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuál es tu edad? "))

if edad < 0:
    print("Edad no válida.")
elif edad >= 18:
    print(f"{nombre}, eres mayor de edad.")
else:
    print(f"{nombre}, eres menor de edad.")