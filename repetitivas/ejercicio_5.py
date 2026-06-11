# Paso 1: Inicializar el acumulador del ahorro total
ahorro_acumulado = 0

# Lista con los nombres de los meses para que el programa sea más visual
meses = [
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

print("=== SIMULADOR DE AHORRO ANUAL ===")

# Paso 2: Ciclo repetitivo para los 12 meses del año
for i in range(12):
    # Solicitar el depósito del mes actual
    deposito = float(input(f"Ingrese la cantidad a depositar en {meses[i]}: $"))
    
    # Validar que no se ingresen depósitos negativos
    while deposito < 0:
        print("El depósito no puede ser una cantidad negativa.")
        deposito = float(input(f"Por favor, ingrese un monto válido para {meses[i]}: $"))
    
    # Paso 3: Sumar el depósito al ahorro acumulado
    ahorro_acumulado += deposito
    
    # Paso 4: Mostrar el saldo parcial después de este depósito
    print(f"-> Saldo actual en {meses[i]}: ${ahorro_acumulado:.2f}\n")

# Paso 5: Mostrar el resultado final al terminar el año
print("=========================================")
print("===        REPORTE FINAL ANUAL        ===")
print("=========================================")
print(f"Total ahorrado después de 12 meses: ${ahorro_acumulado:.2f}")
print("=========================================")
