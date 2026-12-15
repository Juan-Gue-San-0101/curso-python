cantidad = int(input("¿Cuántos números quieres ingresar? "))
numeros = []

for i in range(cantidad):
    n = int(input(f"Número {i + 1}: "))
    numeros.append(n)

print(f"Lista: {numeros}")
print(f"Suma: {sum(numeros)}")
print(f"Promedio: {sum(numeros) / cantidad}")
print(f"Mayor: {max(numeros)}")
print(f"Menor: {min(numeros)}")