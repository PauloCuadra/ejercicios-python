import keyword
import os
os.system("cls")  
from imprimir import enmarcar_4_columnas

print("Palabras clave de Python:")
enmarcar_4_columnas(keyword.kwlist)

print("while es una plaza reservada? RESPUESTA = " + str(keyword.iskeyword("while")))
print(f"estudiante es una palabra reservada? RESPUESTA = {keyword.iskeyword('estudiante')}")
