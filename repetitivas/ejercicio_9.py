# Paso 1: Crear un array (lista) con los números pares en orden descendente
# range(inicio, fin_exclusivo, paso) -> va desde 100 hasta 2 disminuyendo de 2 en 2
numeros = list(range(100, 1, -2))

# Paso 2: Inicializar la variable acumuladora para el producto
producto_total = 1

# Paso 3: Recorrer el array multiplicando cada elemento
for num in numeros:
    producto_total *= num

# Paso 4: Mostrar los resultados solicitados
print("--- ELEMENTOS DEL ARREGO ---")
print(f"Total de elementos en el array: {len(numeros)}")
print(f"Primeros elementos: {numeros[:5]} ... Últimos elementos: {numeros[-5:]}")

print("\n--- OPERACIÓN ---")
# Mostramos de forma compacta la estructura del producto
desarrollo = " x ".join(map(str, numeros[:4])) + " x ... x " + str(numeros[-1])
print(f"Operación realizada: {desarrollo}")

print("\n--- RESULTADO FINAL ---")
print(f"El producto total es:\n{producto_total}")
