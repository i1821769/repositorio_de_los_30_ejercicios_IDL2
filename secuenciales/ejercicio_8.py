

#=======================================
#ingreso de datos
#=======================================
A = float(input("ingrese el lado A: "))
B = float(input("ingrese el lado B: "))
C = float(input("ingrese el lado C: "))
#========================================
#calculos
#========================================
figura1 = B - C
figura2 = (B * (A - C)) / 2
area = figura1 +  figura2 
#========================================
#salida
print("el area del terreno es: ", area)