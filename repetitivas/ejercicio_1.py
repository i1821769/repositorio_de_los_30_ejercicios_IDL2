# Ejercicio 1
# Solicitar el valor de N
n = int(input("Ingrese un número N: "))

# Acumuladores y contadores
suma_pares = 0
suma_impares = 0
cont_pares = 0
cont_impares = 0

# Evaluar cada número en el rango de 1 hasta N
for i in range(1, n + 1):

    if i % 2 == 0:  # si el resultado es 0, el número es par
        suma_pares += i
        cont_pares += 1
    else:           # si el resultado no es 0, el núimero es impar
        suma_impares += i
        cont_impares += 1

promedio_pares = suma_pares / cont_pares
promedio_impares = suma_impares / cont_impares

print("Suma pares:", suma_pares)
print("Promedio pares:", promedio_pares)

print("Suma impares:", suma_impares)
print("Promedio impares:", promedio_impares)
