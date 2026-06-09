def calcular_precio(producto, precio, cantidad):
    total = precio * cantidad
    print(f"{cantidad} {producto}(s) cuestan ${total}")

calcular_precio(
    producto="Cuaderno",
    cantidad=3,
    precio=5000
)