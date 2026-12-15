try:
    numero = int(input("Dame un número entero: "))
    print(f"El doble es: {numero * 2}")
except ValueError:
    print("Eso no es un número válido.")
