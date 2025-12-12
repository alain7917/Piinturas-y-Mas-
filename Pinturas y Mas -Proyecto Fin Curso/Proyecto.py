# -------------------------------
# Pinturas y Más
# Gestión básica de stock
# -------------------------------

# Lista donde se guardarán todos los productos
productos = []


# Muestra el menú principal por pantalla
def mostrar_menu():
    print("\n--- PINTURAS Y MÁS ---")
    print("1. Añadir producto")
    print("2. Vender producto")
    print("3. Ver inventario")
    print("4. Salir")


# Función para añadir un nuevo producto
def añadir_producto():
    # Pedimos los datos al usuario
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio (€): "))
    stock = int(input("Stock inicial: "))

    # Creamos un diccionario con los datos del producto
    producto = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }

    # Añadimos el producto a la lista
    productos.append(producto)

    print("Producto añadido correctamente.")


# Función para vender un producto
def vender_producto():
    # Si no hay productos, no se puede vender nada
    if len(productos) == 0:
        print("No hay productos en la tienda.")
        return  # Sale de la función

    nombre = input("Nombre del producto a vender: ")

    # Recorremos la lista de productos
    for producto in productos:
        # Comparamos nombres ignorando mayúsculas/minúsculas
        if producto["nombre"].lower() == nombre.lower():
            cantidad = int(input("Cantidad a vender: "))

            # Comprobamos si hay suficiente stock
            if cantidad <= producto["stock"]:
                producto["stock"] = producto["stock"] - cantidad
                print("Venta realizada correctamente.")
            else:
                print("No hay suficiente stock.")

            return  # Producto encontrado, salimos

    # Si termina el bucle y no se encontró el producto
    print("Producto no encontrado.")


# Función para mostrar el inventario
def ver_inventario():
    print("\n--- INVENTARIO ---")

    # Comprobamos si la lista está vacía
    if len(productos) == 0:
        print("Inventario vacío.")
        return

    # enumerate sirve para numerar los productos
    for i, producto in enumerate(productos):
        print(
            f"{i + 1}. {producto['nombre']} | "
            f"{producto['precio']} € | "
            f"Stock: {producto['stock']}"
        )


# Función principal del programa
def main():
    opcion = ""

    # Bucle principal del programa
    while opcion != "4":
        mostrar_menu()
        opcion = input("Elige una opción: ")

        # Control de flujo según la opción elegida
        if opcion == "1":
            añadir_producto()
        elif opcion == "2":
            vender_producto()
        elif opcion == "3":
            ver_inventario()
        elif opcion == "4":
            print("Saliendo del sistema...")
        else:
            print("Opción no válida.")

main()


#nose como, pero funciona jajaj ;) 


#Gracrias a Rodrigo Montemayor por el curso ahora lo entiendo un poco mejor y voy a por el otro de python mas IA.



#PD: Gracias a ChatGPT por ayudarme a corregir errores y mejorar el código.