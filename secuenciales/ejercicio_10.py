# =========================================================
# EJERCICIO 10: Desglose de Dinero en un Cajero Automático
# =========================================================

# 1. Entrada de datos
monto = int(input("Ingrese la cantidad de dinero a retirar: S/ "))

# Creamos una variable copia para mantener el registro del monto original
monto_original = monto

# 2. Proceso (Desglose secuencial usando // y %)

# Billetes de 200
b_200 = monto // 200
monto = monto % 200

# Billetes de 100
b_100 = monto // 100
monto = monto % 100

# Billetes de 50
b_50 = monto // 50
monto = monto % 50

# Billetes de 20
b_20 = monto // 20
monto = monto % 20

# Billetes de 10
b_10 = monto // 10
monto = monto % 10

# Monedas de 5
m_5 = monto // 5
monto = monto % 5

# Monedas de 1 (lo que sobra al final de todas las divisiones)
m_1 = monto

# 3. Salida de datos (Resultados)
print("---------------------------------------------")
print(f"  DESGLOSE DE EFECTIVO PARA: S/ {monto_original}")
print("---------------------------------------------")
print(f"Billetes de S/ 200: {b_200}")
print(f"Billetes de S/ 100: {b_100}")
print(f"Billetes de S/  50: {b_50}")
print(f"Billetes de S/  20: {b_20}")
print(f"Billetes de S/  10: {b_10}")
print(f"Monedas  de S/   5: {m_5}")
print(f"Monedas  de S/   1: {m_1}")
print("---------------------------------------------")