while True:
    try:
        n = int(input("Número entero: "))
        break
    except ValueError:
        print("Inválido, intenta de nuevo.")
print(f"Válido: {n}")
