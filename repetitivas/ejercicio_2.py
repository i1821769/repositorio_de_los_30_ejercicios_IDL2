# Contadores
pares = 0
impares = 0
positivos = 0
negativos = 0
neutros = 0

# inicio de ciclo para 10 números
for i in range(10):

    num = int(input(f"Ingrese número {i+1}: "))

    if num % 2 == 0:    # si es par
        pares += 1
    else:               # sino es par, es impar
        impares += 1

    if num > 0:         # Clasificación por signo
        positivos += 1
    elif num < 0:
        negativos += 1
    else:
        neutros += 1

# Resultados
print("Pares:", pares)
print("Impares:", impares)
print("Positivos:", positivos)
print("Negativos:", negativos)
print("Neutros:", neutros)