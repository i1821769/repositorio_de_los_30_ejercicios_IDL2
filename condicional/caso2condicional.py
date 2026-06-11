
# Ingreso de datos
n1 = float(input("Ingrese el primer número: "))
n2 = float(input("Ingrese el segundo número: "))
n3 = float(input("Ingrese el tercer número: "))

# Inicializar mayor y menor con el primer número
mayor = n1
menor = n1

# Determinar el mayor
if n2 > mayor:
    mayor = n2

if n3 > mayor:
    mayor = n3

# Determinar el menor
if n2 < menor:
    menor = n2

if n3 < menor:
    menor = n3

# Mostrar resultados
print("\n--- RESULTADOS ---")
print("El número mayor es:", mayor)
print("El número menor es:", menor)



