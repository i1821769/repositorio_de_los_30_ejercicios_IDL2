import time

print("=== INICIANDO CRONÓMETRO SIMULADO ===")
print("Nota: Presione las teclas 'Ctrl + C' en su teclado para detenerlo.")
print("--------------------------------------")
limite_horas = 1

try:
   # Paso 2: Bucle para las Horas
   for horas in range(limite_horas):
    
     # Paso 3: Bucle para los Minutos (un ciclo de 0 a 59)
     for minutos in range(60):
        
        # Paso 4: Bucle para los Segundos (un ciclo de 0 a 59)
        for segundos in range(60):
            
           # Paso 5: Imprimir el tiempo con formato de dos dígitos (02d)
           # end="\r" permite sobreescribir la misma línea en la pantalla
           print(f"Tiempo Transcurrido -> {horas:02d}:{minutos:02d}:{segundos:02d}", end="\r")
           # Paso 6: Pausa referencial de 1 segundo para ralentizar el procesador
           time.sleep(1)
            
except KeyboardInterrupt:
  print("\nCronómetro detenido")
