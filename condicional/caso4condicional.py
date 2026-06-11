# Solicitar datos al usuario
materias = int(input("Ingrese el número de materias: "))
promedio = float(input("Ingrese el promedio: "))

# Calcular el costo total
total = materias * 100

# Aplicar descuento si corresponde
if promedio >= 18:
    descuento = (materias / 2) * 100 * 0.50
    pago = total - descuento
else:
    descuento = 0
    pago = total

# Mostrar resultados
print("\n--- RESULTADO ---")
print(f"Descuento: S/ {descuento:.2f}")
print(f"Total a pagar: S/ {pago:.2f}")
