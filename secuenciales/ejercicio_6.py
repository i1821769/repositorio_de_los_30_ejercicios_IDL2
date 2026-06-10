# =========================================================
# EJERCICIO 6: Cálculo del Tiempo Vivido por una Persona
# =========================================================

# 1. Entrada de datos
edad_anos = int(input("Ingrese su edad en años: "))

# 2. Proceso (Conversión secuencial)
meses_vividos = edad_anos * 12
semanas_vividas = edad_anos * 52
dias_vividos = edad_anos * 365

# Para las horas, multiplicamos los días totales vividos por 24 horas que tiene un día
horas_vividas = dias_vividos * 24

# 3. Salida de datos
print("---------------------------------------------")
print(f"Usted ha vivido aproximadamente:")
print(f"-> {meses_vividos:,} meses")
print(f"-> {semanas_vividas:,} semanas")
print(f"-> {dias_vividos:,} días")
print(f"-> {horas_vividas:,} horas")
print("---------------------------------------------")