import os 
os.system("cls")

min = int(input("Ingrese un valor minimo: "))
max = int(input("Ingrese otro valor maximo: "))
valor = int(input("Digite un valor entero de comparacion: "))

#Imprimir si valor esta o no entre los valores min y max 
print(f"El valor minimo es {min}")
print(f"El valor maximo es {max}")
rango = (valor>=min) and (valor<=max)
print(f"{valor} esta entre {min} y {max}? RESPUESTA = {rango}")