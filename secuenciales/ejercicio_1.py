# ==========================================
# EJERCICIO 1: Cálculo de Velocidad Final
# ==========================================

# 1. Definición de variables (Datos del problema)
velocidad_inicial_kmh = 0.0  # km/h
aceleracion = 0.8            # m/s^2
tiempo = 30.0                # segundos

# 2. Conversión de unidades
# Para pasar de km/h a m/s se divide entre 3.6
velocidad_inicial_ms = velocidad_inicial_kmh / 3.6

# 3. Proceso (Aplicación de la fórmula física)
# Fórmula: Vf = Vi + a * t
velocidad_final_ms = velocidad_inicial_ms + (aceleracion * tiempo)

# Opcional: Convertir el resultado de vuelta a km/h para mostrar ambos
velocidad_final_kmh = velocidad_final_ms * 3.6

# 4. Salida de datos (Resultados)
print("---------- RESULTADOS ----------")
print("Velocidad final en m/s:", velocidad_final_ms, "m/s")
print("Velocidad final en km/h:", velocidad_final_kmh, "km/h")
print("--------------------------------")