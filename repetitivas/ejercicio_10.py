# Paso 1: Solicitar y validar la cantidad de estudiantes (N entre 5 y 20)
N = int(input("Ingrese la cantidad de estudiantes a registrar (Mínimo 5 - Máximo 20): "))
while N < 5 or N > 20:
    print("Error: La cantidad de alumnos debe estar en el rango de 5 a 20.")
    N = int(input("Por favor, ingrese un valor válido para N: "))

# Paso 2: Crear el arreglo (lista) vacío para almacenar las notas
notas_salon = []

# Paso 3: Ciclo para ingresar y validar la nota de cada estudiante
print("\n--- REGISTRO DE NOTAS (Rango: 0 a 20) ---")
for i in range(1, N + 1):
    nota = float(input(f"Ingrese la nota del estudiante {i}: "))
    # Validar que la nota esté entre 0 y 20
    while nota < 0 or nota > 20:
        print("Nota no válida. El rango correcto es de 0 a 20.")
        nota = float(input(f"Ingrese nuevamente la nota del estudiante {i}: "))
    
    # Agregar la nota válida al arreglo
    notas_salon.append(nota)

# Paso 4: Inicializar variables de procesamiento estadístico
cant_mayores = 0
cant_menores = 0
notas_pares = 0
notas_impares = 0
aprobados = 0
desaprobados = 0

# Obtener los valores extremos usando funciones nativas de listas
mayor_nota = max(notas_salon)
menor_nota = min(notas_salon)
suma_notas = sum(notas_salon)

# Paso 5: Recorrer el arreglo para realizar los conteos solicitados
for n in notas_salon:
    # Contar cuántos tienen la mayor y menor nota
    if n == mayor_nota:
        cant_mayores += 1
    if n == menor_nota:
        cant_menores += 1
        
    # Verificar paridad (convertimos temporalmente a entero para evaluar la paridad matemática básica)
    # Nota: Si se ingresan decimales, la paridad se evalúa sobre la parte entera
    if int(n) % 2 == 0:
        notas_pares += 1
    else:
        notas_impares += 1
        
    # Clasificar según criterio de aprobación (Mínimo 13)
    if n >= 13:
        aprobados += 1
    else:
        desaprobados += 1

# Paso 6: Calcular promedios y porcentajes
promedio_salon = suma_notas / N
porcentaje_aprobados = (aprobados / N) * 100
porcentaje_desaprobados = (desaprobados / N) * 100

# Paso 7: Mostrar los resultados en el formato del reporte solicitado
print("\n" + "="*45)
print("===        REPORTE ESTADÍSTICO FINAL        ===")
print("="*45)
print(f"a) La mayor nota obtenida es:               {mayor_nota}")
print(f"b) La menor nota obtenida es:               {menor_nota}")
print(f"c) Alumnos que obtuvieron la mayor nota:    {cant_mayores}")
print(f"d) Alumnos que obtuvieron la menor nota:    {cant_menores}")
print(f"e) El promedio general de notas del salón:  {promedio_salon:.2f}")
print(f"f) Cantidad de notas con parte entera par:  {notas_pares}")
print(f"g) Cantidad de notas con parte entera impar:{notas_impares}")
print(f"h) Total de alumnos aprobados (Nota >= 13): {aprobados}")
print(f"i) Total de alumnos desaprobados:           {desaprobados}")
print(f"j) Porcentaje de alumnos aprobados:         {porcentaje_aprobados:.2f}%")
print(f"k) Porcentaje de alumnos desaprobados:      {porcentaje_desaprobados:.2f}%")
print("="*45)
