
# Programa para calcular el pago en una llantera

cantidad = int(input("Ingrese la cantidad de llantas: "))

if cantidad < 5:
    precio = 150
else:
    precio = 120

total = cantidad * precio

print("\n--- RESULTADO ---")
print(f"Precio por llanta: S/ {precio:.2f}")
print(f"Total a pagar: S/ {total:.2f}")




