# Ingreso de la hora
HH = int(input("Ingrese la hora (HH): "))
MM = int(input("Ingrese los minutos (MM): "))
SS = int(input("Ingrese los segundos (SS): "))

# Segundos a agregar
N = int(input("Ingrese la cantidad de segundos a agregar: "))

# Convertir la hora a segundos
TotalSegundos = HH * 3600 + MM * 60 + SS

# Sumar los segundos
NuevoTotal = TotalSegundos + N

# Convertir nuevamente a HH:MM:SS
NuevaHora = (NuevoTotal // 3600) % 24
NuevoMinuto = (NuevoTotal % 3600) // 60
NuevoSegundo = (NuevoTotal % 3600) % 60

# Mostrar resultado
print("\nLa nueva hora es:")
print(f"{NuevaHora:02d}:{NuevoMinuto:02d}:{NuevoSegundo:02d}")