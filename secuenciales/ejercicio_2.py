# ==========================================
# EJERCICIO 2: Promedio de 4 Exámenes
# ==========================================

# 1. Entrada de datos (Leer las calificaciones)
# Usamos float() porque las notas pueden tener decimales
nota1 = float(input("Ingrese la calificación del examen 1: "))
nota2 = float(input("Ingrese la calificación del examen 2: "))
nota3 = float(input("Ingrese la calificación del examen 3: "))
nota4 = float(input("Ingrese la calificación del examen 4: "))

# 2. Proceso (Calcular el promedio)
# Es fundamental usar paréntesis para que sume todo ANTES de dividir
promedio = (nota1 + nota2 + nota3 + nota4) / 4

# 3. Salida de datos (Mostrar el resultado)
print("--------------------------------")
print(f"El promedio final del estudiante es: {promedio:.2f}")
print("--------------------------------")