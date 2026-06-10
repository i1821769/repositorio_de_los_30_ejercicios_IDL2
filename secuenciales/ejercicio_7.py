# =========================================================
# EJERCICIO 7: Cálculo de Cobro de Estacionamiento
# =========================================================

# 1. Entrada de datos
# Las horas y minutos los ingresamos como números enteros (int)
horas_estacionado = int(input("Ingrese la cantidad de HORAS que utilizó el estacionamiento: "))
minutos_restantes = int(input("Ingrese los MINUTOS restantes: "))

# 2. Proceso (Cálculo secuencial de tarifas)
# Tarifa por hora: S/ 5.00
# Tarifa por minuto: S/ 0.10
cobro_horas = horas_estacionado * 5.00
cobro_minutos = minutos_restantes * 0.10

# Sumamos ambos cobros para obtener el monto final
total_a_pagar = cobro_horas + cobro_minutos

# 3. Salida de datos (Resultados)
print("---------------------------------------------")
print("             DETALLE DE COMPROBANTE          ")
print("---------------------------------------------")
print(f"Cobro por {horas_estacionado} horas:        S/ {cobro_horas:.2f}")
print(f"Cobro por {minutos_restantes} minutos:      S/ {cobro_minutos:.2f}")
print("---------------------------------------------")
print(f"TOTAL A PAGAR:              S/ {total_a_pagar:.2f}")
print("---------------------------------------------")