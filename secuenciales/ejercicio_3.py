# =========================================================
# EJERCICIO 3: Cálculo de Porcentajes de Inversión
# =========================================================

# 1. Entrada de datos (Monto invertido por cada persona)
inversion_persona1 = float(input("Ingrese la inversión de la Persona 1: "))
inversion_persona2 = float(input("Ingrese la inversión de la Persona 2: "))
inversion_persona3 = float(input("Ingrese la inversión de la Persona 3: "))

# 2. Proceso (Cálculos matemáticos)
# Primero sumamos para obtener el total general
total_inversion = inversion_persona1 + inversion_persona2 + inversion_persona3

# Luego calculamos el porcentaje que corresponde a cada uno
porcentaje_p1 = (inversion_persona1 / total_inversion) * 100
porcentaje_p2 = (inversion_persona2 / total_inversion) * 100
porcentaje_p3 = (inversion_persona3 / total_inversion) * 100

# 3. Salida de datos (Resultados)
print("---------------------------------------------")
print(f"Total dinero invertido: ${total_inversion:.2f}")
print("---------------------------------------------")
print(f"Porcentaje Persona 1: {porcentaje_p1:.2f}%")
print(f"Porcentaje Persona 2: {porcentaje_p2:.2f}%")
print(f"Porcentaje Persona 3: {porcentaje_p3:.2f}%")
print("---------------------------------------------")