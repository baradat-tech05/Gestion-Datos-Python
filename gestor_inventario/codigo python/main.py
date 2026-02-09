from funciones import (
    cargar_datos, 
    guardar_datos, 
    agregar_producto, 
    mostrar_inventario, 
    modificar_producto, 
    eliminar_producto
)

def ejecutar_inventario():
    categorias = ["proteinas", "vegetales", "bebidas", "abarrotes"]
    inventario = cargar_datos()

    while True:
        print("\n--- GESTION DE INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Modificar stock")
        print("4. Eliminar producto")
        print("5. Salir")
        
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_producto(inventario, categorias)
        elif opcion == "2":
            mostrar_inventario(inventario)
        elif opcion == "3":
            modificar_producto(inventario)
        elif opcion == "4":
            eliminar_producto(inventario)
        elif opcion == "5":
            guardar_datos(inventario)
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion no valida, intente de nuevo.")

if __name__ == "__main__":
    ejecutar_inventario()