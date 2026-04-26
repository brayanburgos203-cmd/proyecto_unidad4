def mostrar_menu_principal():
    print("\n--- SISTEMA DE GESTIÓN DE RESTAURANTE ---")
    print("1. Ver menú actual")
    print("2. Agregar o actualizar producto")
    print("3. Eliminar producto")
    print("4. Tomar pedido y calcular cuenta")
    print("5. Salir")
    print("-----------------------------------------------")

def ver_menu(inventario):
    if not inventario:
        print("\n El menú está vacío. ¡Agrega productos primero!")
        return
    print("\n--- MENÚ DEL RESTAURANTE ---")
    for producto, precio in inventario.items():
        print(f"- {producto}: ${precio:,.2f}")
    print("----------------------------")

def agregar_producto(inventario):
    producto = input("Ingresa el nombre del producto: ").strip().title()
    try:
        precio = float(input(f"Ingresa el precio de '{producto}': $"))
        inventario[producto] = precio
        print(f"\n Producto '{producto}' guardado con éxito a ${precio:,.2f}.")
    except ValueError:
        print("\n Error: Por favor ingresa un valor numérico para el precio.")

def eliminar_producto(inventario):
    producto = input("Ingresa el nombre del producto a eliminar: ").strip().title()
    if producto in inventario:
        del inventario[producto]
        print(f"\n Producto '{producto}' eliminado del menú.")
    else:
        print(f"\n El producto '{producto}' no existe en el menú.")

def calcular_cuenta(inventario):
    if not inventario:
        print("\nNo puedes tomar pedidos porque el menú está vacío.")
        return

    total = 0.0
    pedido = []
    
    print("\n --- TOMANDO PEDIDO ---")
    print("(Escribe 'listo' cuando termines el pedido)")
    
    while True:
        item = input("\nProducto a pedir: ").strip().title()
        if item.lower() == 'listo':
            break
        
        if item in inventario:
            try:
                cantidad = int(input(f"¿Cuántas unidades de '{item}'?: "))
                if cantidad > 0:
                    subtotal = inventario[item] * cantidad
                    total += subtotal
                    pedido.append((cantidad, item, subtotal))
                    print(f"✔️ Agregado: {cantidad}x {item} = ${subtotal:,.2f}")
                else:
                    print("La cantidad debe ser mayor a 0.")
            except ValueError:
                print("Error: Ingresa un número entero para la cantidad.")
        else:
            print(f"'{item}' no está en el menú. Revisa bien el nombre.")

    if pedido:
        print("\n --- FACTURA ---")
        for cantidad, item, subtotal in pedido:
            print(f"{cantidad}x {item} ........... ${subtotal:,.2f}")
        print("------------------")
        print(f"TOTAL A PAGAR: ${total:,.2f}")
    else:
        print("\nPedido cancelado o vacío.")

def main():
    inventario = {} 
    while True:
        mostrar_menu_principal()
        opcion = input("Elige una opción (1-5): ").strip()
        
        if opcion == '1':
            ver_menu(inventario)
        elif opcion == '2':
            agregar_producto(inventario)
        elif opcion == '3':
            eliminar_producto(inventario)
        elif opcion == '4':
            calcular_cuenta(inventario)
        elif opcion == '5':
            print("\n Saliendo del sistema... ¡Que tengas un gran día! 👋")
            break
        else:
            print("\n Opción no válida. Por favor, elige un número del 1 al 5.")


if __name__ == "__main__":
    main()