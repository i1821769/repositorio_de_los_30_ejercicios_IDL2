# solicitar la cantidad total de elementos
n = int(input("Cantidad de números: "))

# Leer número para inicializar el mayor y menor
num = int(input("Ingrese número: "))

mayor = num
menor = num

# inicio del clclo
for i in range(n-1):

    num = int(input("Ingrese número: "))

    if num > mayor:
        mayor = num

    if num < menor:
        menor = num

# mostrar valor
print("Mayor:", mayor)
print("Menor:", menor)