# =========================================================
# EJERCICIO 4: Cálculo de Sueldo con Comisiones
# =========================================================

# 1. Entrada de datos
sueldo_base = float(input("Ingrese el sueldo base del vendedor: "))
venta1 = float(input("Ingrese el monto de la venta 1: "))
venta2 = float(input("Ingrese el monto de la venta 2: "))
venta3 = float(input("Ingrese el monto de la venta 3: "))

# 2. Proceso (Cálculos en secuencia)
# Primero sumamos las tres ventas del mes
total_ventas = venta1 + venta2 + venta3

# Calculamos el 25% de comisión (multiplicar por 0.25 es lo mismo que el 25%)
dinero_comision = total_ventas * 0.25

# Calculamos el ingreso total sumando el sueldo fijo más las comisiones ganadas
sueldo_total_mes = sueldo_base + dinero_comision

# 3. Salida de datos (Resultados)
print("---------------------------------------------")
print(f"Total dinero por comisiones (25%): ${dinero_comision:.2f}")
print(f"Sueldo total a recibir en el mes:   ${sueldo_total_mes:.2f}")
print("---------------------------------------------")