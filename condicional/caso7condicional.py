# Solicitar datos al usuario
minutos = int(input("Ingrese duración de la llamada (minutos): "))
dia = input("Ingrese el día (Domingo/Otro): ")
turno = input("Ingrese el turno (Diurno/Nocturno): ")

# Calcular costo de la llamada
if minutos <= 5:
    costo = minutos * 1.00

elif minutos <= 8:
    costo = 5 * 1.00 + (minutos - 5) * 0.80

elif minutos <= 10:
    costo = 5 * 1.00 + 3 * 0.80 + (minutos - 8) * 0.70

else:
    costo = 5 * 1.00 + 3 * 0.80 + 2 * 0.70 + (minutos - 10) * 0.50

# Calcular impuesto
if dia.lower() == "domingo":

    if turno.lower() == "nocturno":
        impuesto = costo * 0.05
    else:
        impuesto = costo * 0.03

else:
    impuesto = 0

# Calcular total
total = costo + impuesto

# Mostrar resultados
print("\n--- DETALLE DE LA LLAMADA ---")
print(f"Costo de la llamada: S/ {costo:.2f}")
print(f"Impuesto: S/ {impuesto:.2f}")
print(f"Total a pagar: S/ {total:.2f}")
