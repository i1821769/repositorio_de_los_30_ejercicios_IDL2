import math

# Ingreso de datos
a = float(input("Ingrese el lado 1: "))
b = float(input("Ingrese el lado 2: "))
c = float(input("Ingrese el lado 3: "))

# Determinar el tipo de triángulo
if a == b and b == c:
    perimetro = a + b + c
    print("\nTriángulo Equilátero")
    print(f"Perímetro = {perimetro:.2f}")

elif a == b or a == c or b == c:
    print("\nTriángulo Isósceles")

    if a == b:
        print("Los lados iguales son: a y b")

    if a == c:
        print("Los lados iguales son: a y c")

    if b == c:
        print("Los lados iguales son: b y c")

else:
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))

    print("\nTriángulo Escaleno")
    print(f"Área = {area:.2f}")
    