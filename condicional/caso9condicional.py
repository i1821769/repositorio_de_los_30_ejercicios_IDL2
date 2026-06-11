# Solicitar datos al usuario
cantidad = int(input("Ingrese cantidad de camisas: "))
precio = float(input("Ingrese precio por camisa: S/ "))

# Calcular total de compra
total = cantidad * precio

# Determinar descuento
if cantidad >= 1 and cantidad <= 4:
    descuento = total * 0.125

elif cantidad >= 5 and cantidad <= 8:
    descuento = total * 0.20

elif cantidad > 8:
    descuento = total * 0.315

else:
    descuento = 0

# Calcular pago final
pagoFinal = total - descuento

# Mostrar resultados
print("\n--- RESUMEN DE COMPRA ---")
print(f"Compra sin descuento: S/ {total:.2f}")
print(f"Descuento aplicado: S/ {descuento:.2f}")
print(f"Total a pagar: S/ {pagoFinal:.2f}")
