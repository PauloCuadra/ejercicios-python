import keyword as keyboard

def enmarcar_4_columnas(lista):
    columnas = 4
    ancho = 15

    print("+" + "-" * (ancho * columnas + columnas + 1) + "+")
    print("|" + " PALABRAS RESERVADAS ".center(ancho * columnas + columnas - 1) + "|")
    print("+" + "-" * (ancho * columnas + columnas + 1) + "+")

    for i in range(0, len(lista), columnas):
        fila = lista[i:i + columnas]

        while len(fila) < columnas:
            fila.append("")

        print("| " + " | ".join(f"{palabra:<{ancho - 2}}" for palabra in fila) + " |")

    print("+" + "-" * (ancho * columnas + columnas + 1) + "+")


enmarcar_4_columnas(keyboard.kwlist)