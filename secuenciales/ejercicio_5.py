# =========================================================
# EJERCICIO 5: Cálculo de Interés Bancario (1 Año)
# =========================================================

# 1. Entrada de datos
capital_inicial = float(input("Ingrese el capital que desea invertir ($): "))

# 2. Proceso (Secuencial)
# Tasa de interés mensual fija: 2% (0.02)
# Tiempo: 1 año equivale a 12 meses
tasa_mensual = 0.02
meses_en_un_ano = 12

# Calculamos la ganancia total multiplicando el capital por la tasa y por los 12 meses
ganancia_final = capital_inicial * tasa_mensual * meses_en_un_ano

# Calculamos cuánto dinero tendrá en total el usuario (Capital + Ganancia)
total_acumulado = capital_inicial + ganancia_final

# 3. Salida de datos
print("---------------------------------------------")
print(f"Ganancia obtenida después de 1 año: ${ganancia_final:.2f}")
print(f"Monto total en el banco (con intereses): ${total_acumulado:.2f}")
print("---------------------------------------------")