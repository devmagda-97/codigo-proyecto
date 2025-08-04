import datetime

# Base de datos simulada
inventario = []

# === Funciones de entrada segura ===

def leer_fecha(mensaje):
    while True:
        fecha_str = input(mensaje)
        try:
            return datetime.datetime.strptime(fecha_str, "%Y-%m-%d").date()
        except ValueError:
            print("Formato inválido. Usa YYYY-MM-DD.")

def leer_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Ingrese un número positivo.")
        except ValueError:
            print("Ingrese un número válido.")

def leer_decimal(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Ingrese un número positivo.")
        except ValueError:
            print("Ingrese un número decimal válido.")

# === Funciones del sistema ===

def crear_producto():
    print("\nREGISTRO DE NUEVO PRODUCTO")
    nombre = input("Nombre del medicamento: ").strip()
    stock = leer_entero("Cantidad en stock: ")
    precio = leer_decimal("Precio (S/): ")
    fecha_venc = leer_fecha("Fecha de vencimiento (YYYY-MM-DD): ")

    producto = {
        "id": len(inventario) + 1,
        "nombre": nombre,
        "stock": stock,
        "precio": precio,
        "fecha_vencimiento": fecha_venc
    }

    inventario.append(producto)
    print("Producto agregado correctamente.\n")

def mostrar_productos():
    print("\nLISTA DE PRODUCTOS")
    if not inventario:
        print("No hay productos registrados.\n")
        return

    print(f"{'ID':<4} {'Nombre':<20} {'Stock':<7} {'Precio(S/)':<12} {'Vencimiento':<12}")
    print("-" * 60)

    for prod in inventario:
        print(f"{prod['id']:<4} {prod['nombre']:<20} {prod['stock']:<7} S/{prod['precio']:<10.2f} {prod['fecha_vencimiento']}")
    print()

def actualizar_producto():
    print("\nACTUALIZAR PRODUCTO")
    id_prod = leer_entero("Ingrese el ID del producto: ")

    for prod in inventario:
        if prod["id"] == id_prod:
            print("Deje vacío si no desea modificar un campo.")
            nombre = input("Nuevo nombre: ").strip()
            stock_str = input("Nuevo stock: ")
            precio_str = input("Nuevo precio (S/): ")
            fecha_str = input("Nueva fecha de vencimiento (YYYY-MM-DD): ")

            if nombre:
                prod["nombre"] = nombre
            if stock_str:
                try:
                    prod["stock"] = int(stock_str)
                except ValueError:
                    print("Stock inválido. Se mantuvo el anterior.")
            if precio_str:
                try:
                    prod["precio"] = float(precio_str)
                except ValueError:
                    print("Precio inválido. Se mantuvo el anterior.")
            if fecha_str:
                try:
                    prod["fecha_vencimiento"] = datetime.datetime.strptime(fecha_str, "%Y-%m-%d").date()
                except ValueError:
                    print("Fecha inválida. Se mantuvo la anterior.")

            print("Producto actualizado.\n")
            return

    print("Producto no encontrado.\n")

def eliminar_producto():
    print("\nELIMINAR PRODUCTO")
    id_prod = leer_entero("Ingrese el ID del producto: ")

    for prod in inventario:
        if prod["id"] == id_prod:
            confirm = input(f"¿Está seguro de eliminar '{prod['nombre']}'? (s/n): ").lower()
            if confirm == 's':
                inventario.remove(prod)
                print("Producto eliminado.\n")
            else:
                print("Eliminación cancelada.\n")
            return

    print("Producto no encontrado.\n")

def productos_por_vencer():
    print("\nPRODUCTOS POR VENCER (30 días)")
    hoy = datetime.date.today()
    proximos = [p for p in inventario if 0 <= (p["fecha_vencimiento"] - hoy).days <= 30]

    if not proximos:
        print("No hay productos próximos a vencer.\n")
        return

    for prod in proximos:
        dias_restantes = (prod["fecha_vencimiento"] - hoy).days
        print(f"{prod['nombre']} vence en {dias_restantes} días ({prod['fecha_vencimiento']})")
    print()

# === Menú principal ===

def menu_botica():
    while True:
        print('\n===== SISTEMA DE INVENTARIO - BOTICA "MI SALUD" =====')
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Ver productos por vencer")
        print("6. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            productos_por_vencer()
        elif opcion == "6":
            print("Gracias por usar el sistema. Hasta luego.")
            break
        else:
            print("Opción no válida.\n")

# === Ejecutar ===

menu_botica()