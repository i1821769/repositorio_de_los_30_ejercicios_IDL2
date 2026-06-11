# Paso 1: Solicitar los dos números al usuario
num1 = int(input("Ingrese el primer número entero: "))
num2 = int(input("Ingrese el segundo número entero: "))

# Validar que los números no sean negativos (el factorial no existe para negativos)
if num1 < 0 or num2 < 0:
    print("Error: El factorial solo está definido para números mayores o iguales a cero.")
else:
    print("\n--- DESARROLLO DE LOS FACTORIALES ---")

    # --- PROCESAR EL PRIMER NÚMERO ---
    factorial1 = 1
    secuencia1 = []
    # El factorial de 0 es 1 por definición, si es mayor a 0 hacemos el ciclo
    for i in range(1, num1 + 1):
        factorial1 *= i
        secuencia1.append(str(i))
    
    # Unir la lista con la letra 'x' para mostrar el desarrollo visual
    desarrollo1 = "x".join(secuencia1) if num1 > 0 else "1"
    print(f"{num1}! -> {desarrollo1} = {factorial1}")

    # --- PROCESAR EL SEGUNDO NÚMERO ---
    factorial2 = 1
    secuencia2 = []
    for j in range(1, num2 + 1):
        factorial2 *= j
        secuencia2.append(str(j))
        
    desarrollo2 = "x".join(secuencia2) if num2 > 0 else "1"
    print(f"{num2}! -> {desarrollo2} = {factorial2}")

    # --- DETERMINAR HASTA QUÉ MÚLTIPLO SON IGUALES ---
    # La coincidencia máxima siempre estará limitada por el número más pequeño de los dos
    if num1 == 0 or num2 == 0:
        print(">> Coinciden únicamente en el valor inicial 1 (debido al factorial de 0).")
    else:
        # Usamos la función min() para encontrar matemáticamente el número menor
        menor_valor = min(num1, num2)
        print(f">> Son iguales hasta el múltiplo {menor_valor}")
