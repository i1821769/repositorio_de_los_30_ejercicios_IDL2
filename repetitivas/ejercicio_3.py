# Paso 1: Solicitar la cantidad de números (N) y el número de referencia (X)
N = int(input("¿Cuántos números desea ingresar en el conjunto?: "))

if N <= 0:
    print("La cantidad de números debe ser mayor a cero.")
else:
    X = float(input("Ingrese el número de referencia X: "))
    
    # Paso 2: Inicializar los contadores para cada condición
    menores_X = 0
    mayores_X = 0
    iguales_X = 0
    entre_1_y_X = 0
    ninguna_condicion = 0
    
    # Paso 3: Ciclo para leer los N números y evaluarlos
    for i in range(1, N + 1):
        num = float(input(f"Ingrese el número {i}: "))
        
        # Bandera para comprobar si el número cumple AL MENOS una condición
        cumplio_algo = False
        
        # Condición 1: Menores que X
        if num < X:
            menores_X += 1
            cumplio_algo = True
            
        # Condición 2: Mayores que X
        if num > X:
            mayores_X += 1
            cumplio_algo = True
            
        # Condición 3: Iguales a X
        if num == X:
            iguales_X += 1
            cumplio_algo = True
            
        # Condición 4: Comprendidos entre 1 y X (inclusive)
        # Nota: Funciona si X es mayor que 1 (ej. entre 1 y 10) o menor que 1 (ej. entre 1 y -5)
        if (1 <= num <= X) or (X <= num <= 1):
            entre_1_y_X += 1
            cumplio_algo = True
            
        # Condición 5: No cumple ninguna de las anteriores
        if not cumplio_algo:
            ninguna_condicion += 1

    # Paso 4: Calcular los porcentajes
    porc_menores = (menores_X / N) * 100
    porc_mayores = (mayores_X / N) * 100
    porc_iguales = (iguales_X / N) * 100
    porc_entre_1_X = (entre_1_y_X / N) * 100
    porc_ninguna = (ninguna_condicion / N) * 100

    # Paso 5: Mostrar los resultados en pantalla
    print(f"\n--- REPORTE DE PORCENTAJES (Total de números: {N} | X = {X}) ---")
    print(f"• Porcentaje de números menores que X:         {porc_menores:.2f}%")
    print(f"• Porcentaje de números mayores de X:          {porc_mayores:.2f}%")
    print(f"• Porcentaje de números iguales de X:          {porc_iguales:.2f}%")
    print(f"• Porcentaje de números entre 1 y X:           {porc_entre_1_X:.2f}%")
    print(f"• Porcentaje de números sin condición alguna:  {porc_ninguna:.2f}%")
