# Ingreso de datos
n1 = int(input("Ingrese el primer número: "))
n2 = int(input("Ingrese el segundo número: "))
n3 = int(input("Ingrese el tercer número: "))

# Validar que los números sean diferentes
if n1 == n2 or n1 == n3 or n2 == n3:
    print("Error: Los números deben ser diferentes.")

else:
    # Determinar mayor, medio y menor
    if n1 > n2 and n1 > n3:
        mayor = n1

        if n2 > n3:
            medio = n2
            menor = n3
        else:
            medio = n3
            menor = n2

    elif n2 > n1 and n2 > n3:
        mayor = n2

        if n1 > n3:
            medio = n1
            menor = n3
        else:
            medio = n3
            menor = n1

    else:
        mayor = n3

        if n1 > n2:
            medio = n1
            menor = n2
        else:
            medio = n2
            menor = n1

    # Solicitar tipo de orden
    orden = input("Ingrese A para Ascendente o D para Descendente: ").upper()

    # Mostrar resultado
    if orden == "A":
        print("\nNúmeros ordenados de forma ascendente:")
        print(menor, medio, mayor)

    elif orden == "D":
        print("\nNúmeros ordenados de forma descendente:")
        print(mayor, medio, menor)

    else:
        print("Opción de orden no válida.")