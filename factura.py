producto = input("Digite el nombre del producto: ")
precio = float(input("Digite el precio: "))
cantidad = int(input("Digite la cantidad: "))

subtotal = precio * cantidad

print("\n--- FACTURA ---")
print("Producto:", producto)
print("Precio:", precio)
print("Cantidad:", cantidad)
print("Subtotal:", subtotal)