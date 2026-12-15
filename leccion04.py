def tabla(num):
    for i in range(1, 11):
        resultado = num * i
        print(f"{num} x {i} = {resultado}")


numero = int(input("Dame un número entero: "))
tabla(numero)

otro = int(input("Dame otro número entero: "))
tabla(otro)
