# Paso 1: Inicializar variables de conteo y acumuladores
total_asistentes = 0
hombres = 0
mujeres = 0
suma_edad_hombres = 0
suma_edad_mujeres = 0

# Variables para controlar la edad mayor y menor global
edad_mayor = None
edad_menor = None

print("=== REGISTRO DE ASISTENTES A LA FIESTA ===")

# Paso 2: Bucle condicional (se ejecuta al menos una vez)
while True:
    print(f"\n--- Datos del Asistente N° {total_asistentes + 1} ---")
    
    # Lectura y validación de la edad
    edad = int(input("Ingrese la edad: "))
    while edad < 0 or edad > 120:
        print("Edad no válida. Ingrese una edad real.")
        edad = int(input("Ingrese la edad: "))
        
    # Lectura y validación del sexo
    sexo = input("Ingrese el sexo (H para Hombre / M para Mujer): ").upper()
    while sexo not in ["H", "M"]:
        print("Opción inválida. Use 'H' o 'M'.")
        sexo = input("Ingrese el sexo (H / M): ").upper()
        
    # Paso 3: Registrar el asistente y clasificar por sexo
    total_asistentes += 1
    
    if sexo == "H":
        hombres += 1
        suma_edad_hombres += edad
    else:
        mujeres += 1
        suma_edad_mujeres += edad
        
    # Paso 4: Determinar la edad mayor y menor de toda la fiesta
    if edad_mayor is None or edad > edad_mayor:
        edad_mayor = edad
    if edad_menor is None or edad < edad_menor:
        edad_menor = edad
        
    # Paso 5: Preguntar al usuario si desea continuar
    continuar = input("\n¿Desea registrar a otra persona? (S/N): ").upper()
    if continuar == "N":
        break  # Rompe el bucle infinito y salta al reporte

# Paso 6: Calcular promedios evitando la división por cero
promedio_hombres = (suma_edad_hombres / hombres) if hombres > 0 else 0
promedio_mujeres = (suma_edad_mujeres / mujeres) if mujeres > 0 else 0

# Paso 7: Mostrar los resultados finales
print("\n=========================================")
print("===          REPORTE FINAL            ===")
print("=========================================")
print(f"• Total de personas que asistieron: {total_asistentes}")
print(f"• Cantidad de Hombres:              {hombres}")
print(f"• Cantidad de Mujeres:              {mujeres}")
print(f"• Promedio de edad de Hombres:      {promedio_hombres:.2f} años")
print(f"• Promedio de edad de Mujeres:      {promedio_mujeres:.2f} años")
print(f"• Persona de MAYOR edad en la fiesta: {edad_mayor} años")
print(f"• Persona de MENOR edad en la fiesta: {edad_menor} años")
print("=========================================")
