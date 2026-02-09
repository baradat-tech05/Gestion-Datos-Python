def guardar_datos(inventario, archivo="inventario.txt"):
    try:
        with open(archivo, "w") as f:
            for nombre, datos in inventario.items():
                cat, prov = datos["info_fija"]
                f.write(f"{nombre},{datos['cantidad']},{datos['precio']},{cat}\n")
        print("Datos guardados en inventario.txt")
    except IOError as e:
        print(f"Error al guardar: {e}")

def cargar_datos(archivo="inventario.txt"):
    inventario = {}
    try:
        with open(archivo, "r") as f:
            for linea in f:
                nombre, cant, precio, cat = linea.strip().split(",")
                inventario[nombre] = {
                    "cantidad": int(cant),
                    "precio": float(precio),
                    "info_fija": (cat, "Proveedor A")
                }
        print("Datos cargados exitosamente.")
    except FileNotFoundError:
        print("No se encontro archivo previo. Iniciando nuevo inventario.")
    return inventario

def solicitar_numero(mensaje, es_entero=False):
    while True:
        try:
            valor_input = input(mensaje)
            valor = int(valor_input) if es_entero else float(valor_input)
            if valor < 0:
                print("Error: No se permiten números negativos.")
            else:
                return valor    
        except ValueError:
            print("Error: Ingresa un número válido.")

def agregar_producto(inventario, categorias):
    nombre = input("Nombre del producto: ").capitalize()
    if nombre in inventario:
        print(f"El producto {nombre} ya existe.")
        return

    print(f"Categorias validas: {categorias}")
    cat = input("Categoria: ").lower()
    
    if cat in categorias:
        cant = solicitar_numero("Cantidad: ", True)
        pre = solicitar_numero("Precio: ")
        inventario[nombre] = {
            "cantidad": cant, 
            "precio": pre, 
            "info_fija": (cat, "Proveedor A")
        }
        print(f"Producto {nombre} agregado correctamente.")
    else:
        print("Error: Categoria no valida.")

def mostrar_inventario(inventario):
    if not inventario:
        print("\nEl inventario esta vacio.")
        return

    print("\n" + "="*60)
    print(f"{'PRODUCTO':<15} | {'STOCK':<8} | {'PRECIO':<10} | {'CATEGORIA'}")
    print("-" * 60)
    
    for nombre, datos in inventario.items():
        cat, prov = datos["info_fija"]
        print(f"{nombre:<15} | {datos['cantidad']:<8} | ${datos['precio']:<9.2f} | {cat}")
    print("="*60)

def modificar_producto(inventario):
    nombre = input("Nombre del producto a modificar: ").capitalize()
    if nombre in inventario:
        inventario[nombre]['cantidad'] = solicitar_numero("Nueva cantidad: ", True)
        print("Producto actualizado.")
    else:
        print("Error: Producto no encontrado.")

def eliminar_producto(inventario):
    nombre = input("Nombre del producto a eliminar: ").capitalize()
    if nombre in inventario:
        del inventario[nombre]
        print(f"Producto {nombre} eliminado.")
    else:
        print("Error: Producto no encontrado.")