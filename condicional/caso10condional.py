# Solicitar datos al usuario
codigo = int(input("Ingrese código de zona: "))
minutos = float(input("Ingrese minutos hablados: "))

# Determinar zona y costo por minuto
if codigo == 10:
    zona = "America del Norte"
    costoMinuto = 2.2

elif codigo == 12:
    zona = "America Central"
    costoMinuto = 2.5

elif codigo == 20:
    zona = "America del Sur"
    costoMinuto = 1.2

elif codigo == 22:
    zona = "Asia"
    costoMinuto = 3.5

elif codigo == 30:
    zona = "Europa"
    costoMinuto = 3.0

elif codigo == 32:
    zona = "África"
    costoMinuto = 3.0

else:
    print("Código no válido")
    exit()

# Calcular costo total
costoTotal = minutos * costoMinuto

# Mostrar resultados
print("\n--- DETALLE DE LA LLAMADA ---")
print(f"Zona Geográfica: {zona}")
print(f"Costo por minuto: S/ {costoMinuto:.2f}")
print(f"Costo total: S/ {costoTotal:.2f}")