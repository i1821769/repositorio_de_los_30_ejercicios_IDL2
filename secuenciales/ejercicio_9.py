# =========================================================
# EJERCICIO 9: Cálculo de Descuento y Cambio en Efectivo
# =========================================================

# 1. Entrada de datos
monto_base = float(input("Ingrese el monto base de la compra (S/): "))
porcentaje_descuento = float(input("Ingrese el porcentaje de descuento (ej. 15 para 15%): "))
dinero_pagado = float(input("Ingrese el dinero en efectivo con el que paga el cliente (S/): "))

# 2. Proceso (Cálculos en secuencia)
# Calculamos cuánto dinero representa el porcentaje de descuento
dinero_descontado = monto_base * (porcentaje_descuento / 100)

# Calculamos el precio final restando el descuento al monto base
monto_con_descuento = monto_base - dinero_descontado

# Calculamos el cambio (vuelto) restando lo que cuesta la compra al dinero entregado
cambio_vuelto = dinero_pagado - monto_con_descuento

# 3. Salida de datos (Resultados)
print("---------------------------------------------")
print("               TICKET DE COMPRA              ")
print("---------------------------------------------")
print(f"Monto Base:                   S/ {monto_base:.2f}")
print(f"Descuento Aplicado ({porcentaje_descuento}%):   S/ {dinero_descontado:.2f}")
print(f"TOTAL A PAGAR:                S/ {monto_con_descuento:.2f}")
print("---------------------------------------------")
print(f"Efectivo Entregado:           S/ {dinero_pagado:.2f}")
print(f"SU CAMBIO (VUELTO):           S/ {cambio_vuelto:.2f}")
print("---------------------------------------------")